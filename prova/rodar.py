from prova import *
import requests as r,subprocess,time,sys,socket,re,traceback,os
bank=json.loads(P('itens.json').read_bytes())
assert hashlib.sha256(P('itens.json').read_bytes()).hexdigest()=='ecf0fc141ac9d6c4b6735d62bc0f983d9ca2e1d8a1f58af2f4baf7480e6d78e3'
def execute(i,engine):
 target=P(f'r{i}.jsonl')
 with socket.socket() as sock:
  sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
 exe=next(P('vk/llama' if engine=='vk' else 'llama').rglob('llama-server.exe'))
 cmd=[str(exe.resolve()),'-m',f'{i}.gguf','--host','127.0.0.1','--port',str(port),'-np','1','-c','1024','-ngl','99','-t','4','-b','256','-ub','256','--no-warmup']
 url=f'http://127.0.0.1:{port}'
 with open(f'{i}-{engine}.log','w') as log:
  p=subprocess.Popen(cmd,stdout=log,stderr=log,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
  try:
   session=r.Session();session.trust_env=False
   for _ in range(360):
    if p.poll()!=None:raise RuntimeError(p.returncode)
    try:
     if session.get(url+'/health',timeout=2).ok:break
    except r.RequestException:pass
    time.sleep(.5)
   else:raise TimeoutError()
   n=len(target.read_text().splitlines()) if target.exists() else 0
   with target.open('a') as f:
    for x in bank[n:]:
     a=session.post(url+'/completion',json=dict(prompt=prompt(x),grammar='root ::= " " [ABCD]',temperature=0,n_predict=4,seed=28122026,cache_prompt=False,stream=False),timeout=90)
     if not a.ok:raise ValueError(a.text[:400])
     y=a.json();answer=y['content'];assert re.fullmatch(' [ABCD]',answer) and not y.get('truncated'),repr(answer)
     print(json.dumps(dict(id=x['id'],answer=answer.strip(),raw=answer,backend=engine,tokens=y.get('tokens_evaluated'),ms=y['timings']['prompt_ms'])),file=f,flush=True)
   print(i,'feito',flush=True)
  finally:
   if p.poll()==None:p.terminate();p.wait(timeout=30)
def complete(i):
 t=P(f'r{i}.jsonl');return t.exists() and len(t.read_text().splitlines())==100
if __name__=='__main__':
 seen=set()
 while True:
  engines=[k for k,v in [('cuda','llama'),('vk','vk/llama')] if list(P(v).rglob('llama-server.exe'))]
  ready=[f.stem for f in P('.').glob('*.gguf') if not complete(f.stem)]
  for i in ready:
   for e in engines:
    if (i,e) in seen:continue
    seen.add((i,e))
    try:
     print('teste',i,e,flush=True);execute(i,e);break
    except Exception:traceback.print_exc()
  if 'loop' not in sys.argv or P('fim').exists():break
  time.sleep(4)
