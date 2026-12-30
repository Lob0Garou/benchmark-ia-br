from auditar import *
assert len(rows)==23
def tabela(f):
 return list(csv.reader(open('../'+f+'.csv',encoding='utf-8-sig'),delimiter=';'))[1:]
for f in ['01-Acertos','02-Consistencia']:
 data=tabela(f)
 assert len(data)==23
 for r in data:
  t=next(x for x in rows if x['name']==r[1])
  if f.startswith('01'):assert list(map(int,r[2:12]))==[t['score'],*t['areas']]
  else:assert list(map(int,r[2:9]))==[t['same'],100-t['same'],t['both'],t['same']-t['both'],t['score'],t['check'],t['check']-t['score']]
data=tabela('Respostas')
assert len(data)==2300
for j,r in enumerate(data):
 t=rows[j//100];k=j%100
 assert r[0]==t['name'] and int(r[1])==k+1 and r[3]==bank[k]['pergunta']
 for off,q,key in [(4,bank,'a'),(7,second,'b')]:
  assert json.loads(r[off])==q[k]['opcoes'] and r[off+1]==t[key][k] and r[off+2]==q[k]['gabarito']
b=calc(17)
with open('../BRaia-erros.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Questão','Área','Enunciado','Resposta 1','Resposta 2','Gabarito','Errou nas duas'])
 for k,(x,y) in enumerate(zip(bank,second)):
  if not b['right'][k] or not b['alt'][k]:w.writerow([k+1,x['area'],x['pergunta'],x['opcoes'][b['a'][k]],y['opcoes'][b['b'][k]],x['opcoes'][x['gabarito']],not (b['right'][k] or b['alt'][k])])
print('Validação completa')
