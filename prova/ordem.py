from prova import *
def girar(x):
 o=x['opcoes'];letters='ABCD';z=x.copy();z['opcoes']=dict(zip(letters,[o[k] for k in 'DABC']));z['gabarito']=letters[(letters.index(x['gabarito'])+1)%4];assert z['opcoes'][z['gabarito']]==o[x['gabarito']];return z
bank2=[girar(x) for x in json.loads(P('itens.json').read_bytes())]
P('ordem2.json').write_bytes(json.dumps(bank2,ensure_ascii=False,indent=1).encode())
