from nativo import *
from ordem import bank2
import sentencepiece as sp
import rodar as rr
def executar(i):
 if i=='125':
  url='https://huggingface.co/limajr/nbr-1b-base/resolve/f732f29d645df58fe4981e37633b7e4e9074bd6b/tokenizer.model'
  p=P('tok125.model')
  if not p.exists():
   a=requests.get(url,timeout=60);a.raise_for_status();p.write_bytes(a.content);P('tok125.url').write_text(url)
  t=sp.SentencePieceProcessor(model_file=str(p));encode=lambda s:[t.bos_id()]+t.encode(s)
 else:
  t=token(i);encode=lambda s:t.encode(s).ids
 src=P('rodar.py').read_text('utf-8-sig')
 src=src[src.index('def execute'):src.index('def complete')].replace('prompt=prompt(x)','prompt=encode(prompt(x))')
 rr.encode=encode
 for prefix,questions in [('b',bank2),('r',json.loads(P('itens.json').read_bytes()))]:
  rr.bank=questions
  exec(src.replace("f'r{i}.jsonl'","f'"+prefix+"{i}.jsonl'"),rr.__dict__)
  rr.execute(i,'vk')
for i in sys.argv[1:]:executar(i)
