from placar import *
pairs=[(0,2),(1,0)]
assert len(bank)==len(second)==100
assert all(set(a['opcoes'].values())==set(b['opcoes'].values()) and a['pergunta']==b['pergunta'] and a['opcoes'][a['gabarito']]==b['opcoes'][b['gabarito']] and a['gabarito']!=b['gabarito'] for a,b in zip(bank,second))
assert all(prompt(x).endswith('Resposta:') and 'gabarito' not in prompt(x) for x in bank+second)
true=[x['opcoes'][x['gabarito']] for x in bank]
for j,c in {3:35+13,4:math.comb(4,2),7:sum(range(1,7))-7,9:'12h45',12:'13ª',13:sum(i%2==0 or i%5==0 for i in range(1,21)),15:17-1,16:str(list(range(2,10,3))),20:'fortaleza'[1:5],22:sum(i for i in range(6) if i%2),26:0,27:-7//3,30:len({1,True,2,2}),46:'R$ 136',47:3*(14-6)+5,48:28//4,50:str(statistics.median([11,2,7,4,19,3])).replace('.',','),51:'38 cm',57:'Machado de Assis',76:'vento leva folhas secas'.split()[1],78:[4,1,8,6][::-1][1],79:'CASA',81:sorted([34,8,12,19],reverse=True)[2],85:'banana'.replace('a','o'),91:'R$ 9'}.items():assert true[j-1]==str(c),(j,true[j-1])
for t in rows:
 assert sum(t['areas'])==t['score'] and t['both']<=min(t['score'],t['check'],t['same']) and sum(t['letters'])==100
 for tag,data in [('a',bank),('b',second)]:
  assert 100-sum(x['opcoes'][y]!=x['opcoes'][x['gabarito']] for x,y in zip(data,t[tag]))==t['score' if tag=='a' else 'check']
print('OK',len(rows),len(rows)*200)
