from validar import *
v={r[0]:r[1] for r in tabela('Versoes')}
for t in rows:t['url']=v[t['name']]
p=P('../index.html')
p.write_text(P('../pagina.html').read_text('utf-8-sig').replace('/*DADOS*/',json.dumps([rows,bank,second,areas],ensure_ascii=False).replace('</','<\\/')),encoding='utf8')
