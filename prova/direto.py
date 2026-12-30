from prova import *
from ordem import bank2
import sys,time
def score(i):
 import torch,torch.nn.functional as F
 torch.set_num_threads(4)
 path=P({162:'pt46',163:'pt48',164:'pt28'}[i])
 if i==164:
  import sentencepiece as sp
  from safetensors.torch import load_file
  tok=sp.SentencePieceProcessor(model_file=str(path/'tokenizer.model'))
  def enc(s):return [2]+tok.encode(s.replace('\n','<|newline|>'))
  w=load_file(str(path/'model.safetensors'))
  def norm(z,p):return F.rms_norm(z,(z.shape[-1],),w['text.'+p+'.weight'],1e-5)
  def linear(z,p):return F.linear(z,w['text.'+p+'.weight'])
  def forward(ids,letters):
   n=len(ids);z=w['text.embed_tokens.weight'][ids]
   angle=torch.outer(torch.arange(n).float(),500000.**(-torch.arange(64)/64)).repeat(1,2)
   co,si=angle.cos(),angle.sin()
   for j in range(32):
    p=f'layers.{j}.';a=norm(z,p+'attn_norm')
    def proj(k):
     t=linear(a,p+'attn.'+k+'_proj').view(n,-1,128).transpose(0,1)
     if k=='v':return t
     t=norm(t,p+'attn.'+k+'_norm');l,r=t.chunk(2,-1)
     return co*t+si*torch.cat((-r,l),-1)
    q,k,v=map(proj,'qkv')
    out=F.scaled_dot_product_attention(q[None],k.repeat_interleave(4,0)[None],v.repeat_interleave(4,0)[None],is_causal=True)
    z=z+linear(out[0].transpose(0,1).reshape(n,-1),p+'attn.o_proj')
    a=norm(z,p+'ffn_norm');z=z+linear(F.silu(linear(a,p+'ffn.gate_proj'))*linear(a,p+'ffn.up_proj'),p+'ffn.down_proj')
   return F.linear(norm(z[-1],'norm'),w['text.lm_head.weight'][letters])
 else:
  from transformers import AutoModelForCausalLM
  from tokenizers import Tokenizer
  tok=Tokenizer.from_file(str(path/'tokenizer.json'))
  def enc(s):return tok.encode(s).ids
  model=AutoModelForCausalLM.from_pretrained(str(path),local_files_only=True,use_safetensors=True,trust_remote_code=False,dtype=torch.float32).eval()
  def forward(ids,letters):return model(torch.tensor([ids]),use_cache=False,logits_to_keep=1).logits[0,-1,letters]
 with torch.inference_mode():
  for prefix,bank in [('b',bank2),('r',json.loads(P('itens.json').read_bytes()))]:
   f=P(f'{prefix}{i}.jsonl')
   start=len(f.read_text().splitlines()) if f.exists() else 0
   with f.open('a') as g:
    for x in bank[start:]:
     ids=enc(prompt(x));options=[enc(prompt(x)+' '+l) for l in 'ABCD']
     assert all(y[:-1]==ids for y in options);letters=[y[-1] for y in options];assert len(set(letters))==4
     vals=forward(ids,letters);assert torch.isfinite(vals).all()
     print(json.dumps(dict(id=x['id'],answer='ABCD'[vals.argmax().item()],logits=vals.tolist(),tokens=len(ids))),file=g,flush=True)
if __name__=='__main__':score(int(sys.argv[1]))
