import json,math,torch
from torch import nn
import torch.nn.functional as F
from safetensors.torch import load_file
from tokenizers import Tokenizer
torch.set_num_threads(4)
tok=Tokenizer.from_file('tokenizer.json')
c=json.load(open('config.json'))
assert (c['hidden_size'],c['num_routed_experts'],c['vocab_size'])==(1536,34,49152)
# Build independent expected schema on meta device
net=nn.Module()
def param(key,*shape):
 m=net
 for name in key.split('.')[:-1]:
  if not hasattr(m,name):m.add_module(name,nn.Module())
  m=getattr(m,name)
 m.register_parameter(key.split('.')[-1],nn.Parameter(torch.empty(shape,device='meta'),requires_grad=False))
param('embed.weight',49152,1536)
param('final_norm.weight',1536)
param('core.alpha',6)
param('core.loop_embed',6,1536)
for part,n in [('prelude',2),('core.blocks',4),('coda',2)]:
 for i in range(n):
  p=f'{part}.{i}.'
  for k in 'qkvo':param(p+'attn.'+k+'_proj.weight',512 if k in 'kv' else 1536,1536)
  for k in ['attn','ffn']:param(p+k+'_norm.weight',1536)
  p+='ffn.'
  d=4096
  if part=='core.blocks':
   param(p+'experts.w_gate_up',34,1536,2816)
   param(p+'experts.w_down',34,1408,1536)
   param(p+'router.weight',34,1536)
   param(f'core.pass_params.0.{i}.router.weight',34,1536)
   p+='shared.';d=768
  param(p+'down.weight',1536,d)
  param(p+'gate_up.weight',2*d,1536)
print(net.load_state_dict(load_file('model.safetensors'),strict=True,assign=True),flush=True)
W=net.state_dict()
def norm(x,p):return F.rms_norm(x,(1536,),W[p+'_norm.weight'],1e-6)
def glu(y):
 g,u=y.chunk(2,-1)
 return F.silu(g)*u
def dense(x,p):return F.linear(glu(F.linear(x,W[p+'gate_up.weight'])),W[p+'down.weight'])
def forward(ids,R=2,adj=False,swap=False,trace=None):
 assert 1<=R<=2 and 0<len(ids)<=2048 and 0 not in ids
 T=len(ids)
 ang=torch.outer(torch.arange(T).float(),500000.**(-torch.arange(64)/64))[:,None,:]
 co,si=ang.cos(),ang.sin()
 def rope(z):
  a,b=z.reshape(T,-1,64,2).unbind(-1) if adj else z.chunk(2,-1)
  x,y=a*co-b*si,a*si+b*co
  return torch.stack([x,y],-1).flatten(-2) if adj else torch.cat([x,y],-1)
 def block(x,part,i,r=0):
  p=f'{part}.{i}.'
  a=norm(x,p+'attn')
  def proj(k):return F.linear(a,W[p+'attn.'+k+'_proj.weight']).view(T,-1,128)
  q,k,v=rope(proj('q')),rope(proj('k')),proj('v')
  z=F.scaled_dot_product_attention(*[u.transpose(0,1)[None] for u in (q,k.repeat_interleave(3,1),v.repeat_interleave(3,1))],is_causal=True)
  x=x+F.linear(z[0].transpose(0,1).reshape(T,-1),W[p+'attn.o_proj.weight'])
  a=norm(x,p+'ffn');p+='ffn.'
  if part!='core.blocks':return x+dense(a,p)
  w=W[f'core.pass_params.0.{i}.router.weight' if bool(r)!=swap else p+'router.weight']
  g,ix=F.linear(a,w).softmax(-1).topk(2);g=g/g.sum(-1,keepdim=True)
  if trace is not None:trace.append(ix)
  y=dense(a,p+'shared.')
  for j in ix.unique().tolist():
   t,l=torch.where(ix==j)
   b=glu(a[t]@W[p+'experts.w_gate_up'][j])@W[p+'experts.w_down'][j]
   y[t]+=b*g[t,l,None]
  return x+y
 h=W['embed.weight'][ids]
 for i in range(2):h=block(h,'prelude',i)
 x=torch.zeros_like(h)
 for r in range(R):
  x=x+W['core.alpha'][r]*h+W['core.loop_embed'][r]
  for i in range(4):x=block(x,'core.blocks',i,r)
 for i in range(2):x=block(x,'coda',i)
 return F.linear(norm(x,'final'),W['embed.weight'])
def encode(s):return tok.encode(s,add_special_tokens=False).ids
