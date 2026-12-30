from prova import *
from collections import Counter
import csv,statistics,itertools,math
names={81:'Guará 0,8B',153:'Tucano3 0,5B Instruct',131:'S5-nano',155:'Tucano3 4B Instruct',40:'Super-Carangas 4B',57:'GAIA 4B',103:'Lumi 4B',87:'LFM3 1,7B BR',79:'Gargantua 2.5',2:'Amadeus-Verbo FI 1,5B',32:'Carangas 0,8B',17:'BRaia 4B v9',111:'Manacá 1B Base',126:'NBR 1B Instruct',147:'Tucano2 Qwen 1,5B',145:'Tucano 2,4B Instruct',50:'Curió 1,1B',123:'Mangaba Base 91M',6:'Amadeus-Verbo FI 3B',45:'Super-Carangas 2B',154:'Tucano3 1,5B Instruct',31:'Carangas 4B',44:'Super-Carangas 0,8B',41:'Carangas 2B',80:'Gargantua 2.5 Lite',1:'Amadeus-Verbo FI 0,5B',82:'Jurema 7B',29:'Canarim 7B Instruct',16:'Bode 7B Alpaca',4:'Amadeus-Verbo FI 7B',129:'Open Cabrita 3B',143:'Tucano 2,4B Base',125:'NBR 1B Base',122:'Mangaba Nano 1M',77:'Gargantua 2 Lite',76:'Gargantua 2',54:'Curió Edu 1,1B',149:'Tucano3 0,5B Base',150:'Tucano3 1,5B Base',151:'Tucano3 4B Base',127:'NBR 1B Portuguese MCQ',113:'Manacá Instruct (comunidade)',0:'Pascal Mini Base'}
names.update({161:"llama-khaos 0,1B",162:"Tupiniquim 150M",163:"Mangaba Agente Zero 409M",164:"IPORÉ 1,6B",165:"Sabiá 7B"})
bases=[161,162,165,0,111,50,123,143,125,122,54,149,150,151]
bank=json.loads(P('itens.json').read_bytes());second=json.loads(P('ordem2.json').read_bytes())
areas=list(dict.fromkeys(x['area'] for x in bank))
keys=[x['gabarito'] for x in bank]
assert Counter(keys)==Counter('ABCD'*25)
def read(i,b=False):
 p=P(('pascal2' if b else 'pascal')+'.jsonl' if i==0 else ('b' if b else 'r')+str(i)+'.jsonl')
 if not p.exists():return []
 lines=p.read_text().splitlines()
 if len(lines)<100:return []
 data=[json.loads(l) for l in lines]
 assert [x['id'] for x in data]==list(range(1,101))
 assert all(x['answer'] in list('ABCD') for x in data)
 return [x['answer'] for x in data]
def calc(i):
 a=read(i);b=read(i,True)
 if not a or not b:return
 right=[int(x==y) for x,y in zip(a,keys)]
 alt=[int(x==y['gabarito']) for x,y in zip(b,second)]
 same=[int(x['opcoes'][u]==y['opcoes'][v]) for x,y,u,v in zip(bank,second,a,b)]
 return dict(i=i,name=names[i],tipo='Base' if i in bases else 'Ajustado',score=sum(right),check=sum(alt),same=sum(same),both=sum(x*y for x,y in zip(right,alt)),areas=[sum(v for v,x in zip(right,bank) if x['area']==area) for area in areas],letters=[a.count(k) for k in 'ABCD'],a=a,b=b,right=right,alt=alt)
rows=sorted(filter(None,map(calc,names)),key=lambda t:(-t['score'],t['name']))
def rank(t):return 1+sum(v['score']>t['score'] for v in rows)
def exact(a,b):
 n=a+b
 return min(1,2*sum(math.comb(n,j) for j in range(min(a,b)+1))/2**n)
if __name__=='__main__':
 print('duas rodadas',len(rows))
 for t in rows:print(rank(t),t['name'],t['score'],t['check'],t['same'],t['letters'])
 print('só primeira',[(i,sum(x==y for x,y in zip(read(i),keys))) for i in names if read(i) and not read(i,True)])

