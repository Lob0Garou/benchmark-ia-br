import random,json,hashlib,pathlib
P=pathlib.Path
def prompt(x):
 return 'Escolha a alternativa correta. Responda apenas com a letra A, B, C ou D.\n'+x['pergunta']+'\n'+'\n'.join(k+') '+v for k,v in x['opcoes'].items())+'\nResposta:'
if __name__=='__main__':
 data="""Se toda caixa verde é leve e nenhuma caixa leve é de ferro, o que é impossível?|Uma caixa verde de ferro|Uma caixa leve azul|Uma caixa de ferro azul|Uma caixa leve verde
Aline chegou antes de Bia. Caio chegou depois de Bia e antes de Davi. Quem chegou em terceiro?|Caio|Aline|Bia|Davi
Qual o próximo termo se as diferenças aumentam de dois em dois? 3, 8, 15, 24, 35.|48|46|47|49
Três pessoas se cumprimentam duas a duas uma única vez. Depois chega uma quarta e cumprimenta todas. Quantos cumprimentos ao todo?|6|7|8|12
Se chove, o jogo é cancelado. O jogo ocorreu. O que segue necessariamente?|Não choveu|Choveu|Houve atraso|O campo estava seco
Só uma das três portas tem um prêmio. A placa A diz 'está em B', a B diz 'não está em B', a C diz 'está em A'. Só uma placa mente. Onde está?|A|B|C|Não se pode determinar
Num dado comum as faces opostas somam 7. A face superior mostra 2. Quanto somam as quatro laterais?|14|15|16|19
Alguns atores são músicos. Todo músico ensaia. O que se pode afirmar?|Algum ator ensaia|Todo ator ensaia|Nenhum músico atua|Todo músico atua
Um relógio atrasa 3 minutos por hora real. Acertado às 8h, o que marca às 13h do mesmo dia?|12h45|12h48|13h15|12h57
Duas moedas honestas são lançadas uma vez cada. Sabendo que saiu pelo menos uma cara, qual a chance de duas caras?|1/3|1/4|1/2|2/3
Hoje é terça. Que dia será daqui a 100 dias?|quinta|quarta|sexta|domingo
Uma fila tem 19 pessoas. Ivo é o sétimo a partir do fim. Qual sua posição a partir do início?|13ª|12ª|14ª|11ª
Considere os inteiros de 1 a 20. Quantos são múltiplos de 2 ou de 5, incluindo os de ambos?|12|14|10|11
Para abrir a sala é obrigatório ter crachá. Lúcia tem crachá. O que é certo?|Ela cumpre um requisito|Ela abriu a sala|Ela é a gerente|Ela pode entrar sem outros controles
Num torneio de eliminação simples com 17 participantes, cada partida elimina um e há um vencedor final. Quantas partidas?|16|17|18|15
Em Python 3, qual o valor de list(range(2,10,3))?|[2, 5, 8]|[2, 5, 8, 10]|[3, 6, 9]|[2, 3, 4]
Em Python 3, x=[1,2]; y=x; y.append(3). Quanto vale len(x)?|3|2|1|Erro
Em JavaScript, qual o resultado de [1,2,3].map(x=>x*2).filter(x=>x>3).length?|2|1|3|0
Em SQL, qual cláusula filtra grupos pelo resultado de COUNT(*) após GROUP BY?|HAVING|WHERE|ORDER BY|DISTINCT
Em Python, qual o valor de 'fortaleza'[1:5]?|orta|fort|ortal|rtal
Qual o custo assintótico de pior caso da busca binária em vetor ordenado de n itens, com acesso direto, na forma mais justa?|Θ(log n)|Θ(n)|Θ(1)|Θ(n²)
Em Python, quanto vale sum(i for i in range(6) if i%2)?|9|6|15|5
Em JavaScript, o que produz typeof null?|"object"|"null"|"undefined"|"boolean"
Em Python, qual expressão cria uma lista superficialmente copiada de a, sendo a uma lista?|a[:]|a|a.append(0)|a.sort()
Em SQL uma coluna tem os valores 4, NULL, 4 e 8. Qual o resultado de COUNT(DISTINCT coluna)?|2|3|4|1
Em JavaScript, qual o valor de 0 ?? 7?|0|7|false|undefined
Em Python 3, qual o resultado de -7 // 3?|-3|-2|2|3
Uma pilha vazia recebe push(8), push(3), pop(), push(5). O que devolve o próximo pop()?|5|8|3|Nada
Qual método HTTP é convencionalmente usado para obter uma representação sem solicitar alteração do recurso?|GET|DELETE|PATCH|POST
Em Python, qual o valor de len({1, True, 2, 2})?|2|3|4|1
Qual frase segue a concordância da norma-padrão?|Havia muitas dúvidas.|Haviam muitas dúvidas.|Existia muitas dúvidas.|Faltava três respostas.
Qual frase emprega corretamente a crase?|Voltei à escola.|Comecei à estudar.|Entreguei à ele.|Fui à pé.
Complete na norma-padrão. 'Não entendi ___ você saiu.'|por que|porque|porquê|por quê
Qual plural está correto?|cidadãos|cidadães|cidadões|cidadãoses
Qual palavra está grafada corretamente?|exceção|excessão|esceção|exeção
Em 'Embora cansada, Lia saiu', que relação embora expressa?|concessão|causa|finalidade|tempo
Em 'O relatório foi enviado por Rui', quem praticou a ação?|Rui|O relatório|O destinatário|Ninguém
Qual palavra é proparoxítona?|lâmpada|café|janela|também
Qual frase contém vocativo?|Paula, feche a porta.|Paula fechou a porta.|A porta é de Paula.|Vi Paula na porta.
Qual a forma adequada para indicar tempo decorrido?|Faz três anos que saí.|Fazem três anos que saí.|Fazem três ano que saí.|Faz três ano que saí.
Qual opção preenche 'Se eu ___ amanhã, aviso' com o futuro do subjuntivo do verbo ver e objeto 'o filme'?|vir o filme|ver o filme|via o filme|visse o filme
Em 'Ele entregou o livro à vizinha', qual pronome substitui apenas 'à vizinha' na norma-padrão?|lhe|o|a|nos
Qual expressão indica oposição?|no entanto|portanto|por isso|além disso
Qual a separação silábica de 'saída'?|sa-í-da|saí-da|s-aí-da|sa-ída
Qual reescrita conserva o sentido de 'Nem todos chegaram cedo'?|Alguém não chegou cedo.|Ninguém chegou cedo.|Todos chegaram cedo.|Só uma pessoa chegou cedo.
Uma mochila de R$ 160 recebe desconto de 15%. Qual o preço final?|R$ 136|R$ 144|R$ 145|R$ 124
Qual o valor de 3 × (14 − 6) + 5?|29|19|39|33
Se 4x − 7 = 21, quanto vale x?|7|6|8|3,5
Uma torneira enche 18 litros em 3 minutos a vazão constante. Em quanto tempo enche 45 litros?|7 min 30 s|6 min 30 s|8 min 15 s|9 min
Qual a mediana de 11, 2, 7, 4, 19 e 3?|5,5|7|4|7,67
Um retângulo tem área 84 cm² e largura 7 cm. Qual o perímetro?|38 cm|19 cm|42 cm|36 cm
Uma quantia aumenta 20% e depois diminui 20% sobre o novo valor. Qual a variação total?|queda de 4%|zero|aumento de 4%|queda de 2%
Qual fração equivale a 0,375?|3/8|3/5|5/8|1/3
Uma receita usa 250 g de farinha para 8 pães iguais. Quanto para 20 pães iguais?|625 g|500 g|750 g|600 g
Uma caixa tem 5 peças pretas e 3 brancas. Qual a probabilidade de retirar duas brancas sem reposição?|3/28|9/64|1/4|3/8
Qual estado tem Fortaleza como capital?|Ceará|Piauí|Maranhão|Pernambuco
Quem escreveu Memórias Póstumas de Brás Cubas?|Machado de Assis|José de Alencar|Lima Barreto|Aluísio Azevedo
Em que estado fica a parte brasileira das Cataratas do Iguaçu?|Paraná|Santa Catarina|Mato Grosso|Rio Grande do Sul
Qual bioma predomina no sertão semiárido nordestino?|Caatinga|Pampa|Pantanal|Amazônia
Qual destas cidades brasileiras foi capital federal imediatamente antes de Brasília?|Rio de Janeiro|Salvador|São Paulo|Goiânia
Qual destes estados pertence à região Norte do Brasil?|Tocantins|Mato Grosso|Goiás|Maranhão
Qual festa de Parintins reúne os bois Garantido e Caprichoso?|Festival Folclórico|Círio de Nazaré|Festa do Divino de Pirenópolis|Festa da Uva
Em qual estado brasileiro nasce o rio São Francisco?|Minas Gerais|Bahia|Alagoas|Sergipe
Qual artista pintou Abaporu?|Tarsila do Amaral|Anita Malfatti|Di Cavalcanti|Candido Portinari
Qual destes estados brasileiros não tem litoral?|Mato Grosso do Sul|Amapá|Espírito Santo|Paraíba
'A loja fecha às 18h, exceto aos sábados, quando encerra duas horas antes.' Quando fecha sábado?|16h|18h|20h|15h
'Rosa devolveu o livro que Nilo emprestou a ela.' Quem recebeu o livro emprestado?|Rosa|Nilo|Ambos|O bibliotecário
'Sem verba para reformar a sede, o grupo adiou a obra, mas manteve as oficinas.' O que foi adiado?|A reforma|As oficinas|O financiamento|A fundação do grupo
'O ingresso inclui almoço ou jantar, à escolha do visitante, e uma bebida.' Qual combinação é garantida?|Uma refeição e uma bebida|Duas refeições|Apenas bebida|Duas bebidas e almoço
'A sessão seria na terça. Por falta de energia, foi transferida para dois dias depois.' Em que dia ficou?|quinta|segunda|quarta|sexta
'João vendeu menos que Iara, e Iara menos que Caíque.' Quem vendeu mais dos três?|Caíque|João|Iara|Os três empataram
'A cidade abriu mais vagas, mas a espera cresceu porque a procura aumentou ainda mais.' Qual a causa declarada da espera maior?|Aumento da procura|Redução de vagas|Fim do serviço|Falta de dados
'Apenas os alunos inscritos até sexta recebem o kit. Léo recebeu o kit.' O que o texto permite concluir?|Léo se inscreveu até sexta|Léo se inscreveu sábado|Léo foi o primeiro inscrito|Léo pagou pelo kit
'O ônibus passa de meia em meia hora a partir das 6h. Sofia chegou às 6h31.' Qual o próximo horário previsto?|7h|6h45|6h59|7h01
'Ana não negou que errou. Negou que tivesse feito isso de propósito.' O que Ana contestou?|A intenção|A ocorrência do erro|A hora do erro|O resultado
Selecione a segunda palavra de 'vento leva folhas secas'.|leva|vento|folhas|secas
Ignore a cor e selecione a opção com exatamente três letras.|sol|azul|roxo|amarelo
Leia de trás para frente a sequência 4, 1, 8, 6. Qual é a segunda posição nessa leitura?|8|1|6|4
Use só as iniciais, na ordem, de 'Casa Amarela Sem Água'.|CASA|CASS|ACSA|CAAS
Selecione a opção que contém uma lista JSON válida de dois números inteiros.|[3,4]|[3,4,]|["3",4]|(3,4)
Ordene 34, 8, 12, 19 do maior para o menor e escolha o terceiro.|12|8|19|34
Escolha a única opção em minúsculas, sem espaços e terminada por 9.|rua9|Rua9|rua 9|rua8
Ignore as vogais em 'planeta'. Qual consoante vem por último?|t|a|n|p
Selecione o primeiro múltiplo de 3 na sequência 4, 8, 15, 6, 9.|15|6|9|8
Substitua cada 'a' de 'banana' por 'o' e escolha o resultado.|bonono|banono|bonana|bonon
Use apenas a ficha 'Evento Lua, 18h, sala 4'. Quem vai palestrar?|A ficha não informa|Lua|A diretora|O chefe da sala
Com base apenas em 'Há três bicicletas, duas azuis', quantas são azuis?|Duas|Uma|Três|Não se sabe
Segundo o aviso 'Entrega prevista para julho', em que dia exato ocorrerá a entrega?|Não consta o dia|1º|15|31
Leia 'O relatório de Lume não informa o lucro, só a receita de R$ 900'. Qual a receita?|R$ 900|R$ 0|R$ 450|Não consta
Segundo 'A equipe viajou para Belém', qual meio de transporte foi usado?|Não foi especificado|Barco|Avião|Ônibus
Use apenas 'Kira comprou 3 cadernos iguais por R$ 27 ao todo, sem taxas'. Quanto custou cada um?|R$ 9|R$ 27|R$ 3|Faltam dados
Uma pesquisa diz que 60% dos entrevistados preferem chá. Sem outra informação, quantas pessoas responderam?|Não é possível saber|60|100|600
'A prova ocorreu em maio de 2024. A correção terminou em junho do mesmo ano.' Em que ano terminou a correção?|2024|2023|2025|Não informado
O anúncio diz 'Casa com jardim e garagem'. Segundo o anúncio, quantos quartos há?|Não há essa informação|Um|Dois|Três
'O time Rubi empatou em 2 a 2 com o time Jade'. Quantos gols o Jade marcou nesse jogo?|2|4|0|Indeterminado
Que gás as plantas absorvem como fonte de carbono na fotossíntese?|Dióxido de carbono|Oxigênio|Hélio|Hidrogênio
Qual mudança de estado transforma diretamente um sólido em gás?|Sublimação|Condensação|Fusão|Solidificação
Dois objetos de massas diferentes são soltos da mesma altura no vácuo, perto da superfície da Terra. Qual chega primeiro ao solo?|Chegam juntos|O mais pesado|O mais leve|O mais quente
Qual organela contém a maior parte do DNA de uma célula animal típica nucleada?|Núcleo|Ribossomo|Lisossomo|Complexo de Golgi
Se a frequência de uma onda dobra e a velocidade de propagação permanece igual, o comprimento de onda fica como?|Cai à metade|Dobra|Quadruplica|Fica igual""".splitlines()
 cats=['Lógica','Código','Português','Matemática','Brasil','Leitura','Instruções','Evidência','Ciência']
 areas=sum(([c]*n for c,n in zip(cats,[15,15,15,10,10,10,10,10,5])),[])
 assert len(set(data))==len(areas)==100
 rng=random.Random(28122026);keys=list('ABCD'*25);rng.shuffle(keys);bank=[]
 for i,(row,area,key) in enumerate(zip(data,areas,keys),1):
  q,right,*others=row.split('|');assert len(set([right,*others]))==4
  rng.shuffle(others);others.insert('ABCD'.index(key),right)
  x=dict(id=i,area=area,pergunta=q,opcoes=dict(zip('ABCD',others)),gabarito=key)
  assert x['opcoes'][key]==right;bank.append(x)
 b=json.dumps(bank,ensure_ascii=False,indent=1).encode();P('itens.json').write_bytes(b);print(hashlib.sha256(b).hexdigest(),prompt(bank[0]))
