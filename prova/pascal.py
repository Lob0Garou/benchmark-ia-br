from prova import *
import os
here=P.cwd()
os.chdir('../work')
exec(P('infer.py').read_text('utf-8-sig').split('samples=[')[0])
os.chdir(here)
bank=json.loads(P('itens.json').read_bytes())
letters=[encode(' '+l) for l in 'ABCD'];print(letters,flush=True)
assert all(len(t)==1 for t in letters)
with torch.inference_mode(),open('pascal.jsonl','w') as f:
 for x in bank:
  ids=encode(prompt(x));assert all(encode(prompt(x)+' '+l)==ids+t for l,t in zip('ABCD',letters))
  logits=forward(ids)[-1,[t[0] for t in letters]];ans='ABCD'[int(logits.argmax())]
  print(json.dumps(dict(id=x['id'],answer=ans,logits=logits.tolist())),file=f,flush=True)

