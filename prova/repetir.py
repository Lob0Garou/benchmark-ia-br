import rodar as rr
from prova import *
from ordem import bank2
import time,traceback,sys
rr.bank=bank2
exec(P('rodar.py').read_text('utf-8-sig').split('def execute')[1].split("if __name__")[0].join(['def execute','']).replace("f'r{i}.jsonl'","f'b{i}.jsonl'"),rr.__dict__)
seen=set()
while True:
 for t in P('.').glob('r*.jsonl'):
  i=t.stem[1:]
  if len(t.read_text().splitlines())!=100 or rr.complete(i) or i in seen:continue
  e=json.loads(t.read_text().splitlines()[-1])['backend']
  try:
   seen.add(i);rr.execute(i,e)
  except Exception:traceback.print_exc()
 if 'loop' not in sys.argv or P('fim').exists():break
 time.sleep(10)
