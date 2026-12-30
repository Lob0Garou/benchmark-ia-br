from prova import *
from tokenizers import Tokenizer
import requests,sys
def token(i):
 repo={126:'limajr/nbr-1b-instruct',125:'limajr/nbr-1b-base',127:'limajr/NBR-1B-Portuguese-MCQ',111:'AIInstituteLNCC/manaca-1b-base',113:'menezesbruno/manaca-1b-instruct'}[int(i)]
 p=P(f'tok{i}.json')
 if not p.exists():
  rev=requests.get('https://huggingface.co/api/models/'+repo,timeout=30).json()['sha']
  url='https://huggingface.co/'+repo+'/resolve/'+rev+'/tokenizer.json'
  a=requests.get(url,timeout=60);a.raise_for_status();p.write_bytes(a.content);P(f'tok{i}.url').write_text(url)
 return Tokenizer.from_file(str(p))
if __name__=='__main__':
 for i in sys.argv[1:]:
  tok=token(i)
  print(i,tok.encode(' A').tokens,tok.encode(' A').ids,tok.encode(' B').ids,tok.encode(' C').ids,tok.encode(' D').ids)
  print(tok.encode('Resposta: A').tokens,tok.encode('Resposta: A').ids,tok.encode('Olá\nBrasil').tokens)
