# 23 IAs brasileiras na mesma prova

[Explorar o benchmark](https://yuriqueiroz.com.br/benchmark-ia.html) · [Questões em que a BRaia errou](https://yuriqueiroz.com.br/benchmark-ia.html?modelo=17&filtro=erros#consulta) · [Baixar recorte da BRaia](BRaia-erros.csv)

Yuri Queiroz · 28 de dezembro de 2026 · 100 questões autorais em português, 23 versões locais e duas ordens. Inclui projetos brasileiros e colaborações internacionais com liderança brasileira, como o Tucano. Seleção intencional por disponibilidade e execução local.

O Super-Carangas 4B acertou 73 na primeira ordem, seguido de BRaia e S5-nano com 72. A diferença de uma questão não demonstra superioridade geral. BRaia e Lumi mantiveram 78 escolhas. A BRaia acertou 62 nas duas, errou 21 nas duas e acertou só uma vez em 17. Dos 21 erros duplos, 16 repetiram a mesma alternativa e 5 mudaram de uma errada para outra.

![Acertos por área](01-Acertos.png)
![Consistência](02-Consistencia.png)

## Dados e método

- [Prova e gabarito](prova/itens.json) e [segunda ordem](prova/ordem2.json). Semente 28122026. [Gerador e texto exato](prova/prova.py). Cada item começa sem histórico, sem ferramentas ou exemplos. A saída é restrita a A, B, C ou D, precedida por espaço. A correção usa igualdade com o gabarito, sem juiz de IA.
- [Respostas](Respostas.csv) contém 2.300 linhas pareadas, duas escolhas por linha. CSV UTF-8 separado por ponto e vírgula. Os registros por execução estão em prova, com prefixo r para a primeira ordem e b para a segunda. A exceção é pascal.jsonl e pascal2.jsonl. [IDs internos](prova/modelos.json) e [origem, revisão, tamanho e SHA-256 dos pesos](Versoes.csv).
- [Acertos](01-Acertos.csv). Uma questão vale um ponto, sem pesos adicionais. Lógica, leitura de código e português têm 15 itens cada. Matemática, Brasil, leitura, instruções e suficiência das evidências têm 10 cada. Ciência tem 5. Empates compartilham posição. O gabarito distribui 25 itens por letra.
- [Consistência](02-Consistencia.csv). A segunda ordem desloca cada alternativa uma posição à frente, de D para A ao fechar o ciclo. Consistência conta o mesmo texto escolhido, mesmo quando errado. A execução da segunda ordem pode preceder a primeira cronologicamente. As notas não são somadas. O recorte de erros inclui a união das duas rodadas.

## Recalcular sem GPU

Na raiz do clone, use Python 3.12 com as verificações assert habilitadas. Nenhum pacote externo é necessário para a conferência.

    cd prova
    python -X utf8 validar.py
    python -X utf8 placar.py
    python -X utf8 gerar.py

A validação compara os 4.600 registros com o CSV, confere a rotação, a distribuição do gabarito, alguns itens objetivos e as notas publicadas. Também recria o recorte da BRaia. gerar.py produz index.html para abrir no navegador. Os PNG são instantâneos da edição. As perguntas já estão nos arquivos, evite executar o gerador da prova sobre o original.

## Inferência local

Windows, Core i7-13620H, 16 GB RAM, RTX 4050 Laptop 6 GB. Python 3.12, PyTorch 2.11.0 CPU. Foram usados 21 GGUF e dois modelos com pesos Safetensors em FP32. A versão de cada quantização consta no nome do arquivo em Versoes.csv. Alguns arquivos são conversões de terceiros. Não redistribuímos pesos. Respeite os termos de cada repositório.

Para repetir a inferência, trabalhe em cópia à parte, sem os JSONL originais. Preserve as duas provas. Os scripts retomam arquivos existentes. Confira o SHA-256 de cada download. Instale requests, tokenizers, torch, safetensors e sentencepiece conforme a rota. A execução completa requer dezenas de GB e depende de os arquivos continuarem disponíveis.

1. Para GGUF, use [llama.cpp b13759](https://github.com/ggml-org/llama.cpp/releases/tag/b13759). Extraia a distribuição de Windows e suas DLLs em prova/llama ou a Vulkan em prova/vk/llama. Salve um arquivo por vez como ID.gguf em prova. Execute rodar.py e repetir.py a partir dessa pasta. O servidor usa localhost em porta temporária, contexto 1024, 4 threads, lote 256, uma sequência, temperatura zero, limite de 4 tokens, sem cache de prompt solicitado e gramática de espaço e letra. O campo backend identifica a distribuição do executável, sem garantir execução integral em GPU.
2. Para NBR Instruct (126), a tokenização GGUF falhou. Baixe a revisão registrada em prova/tok126.url como prova/tok126.json e execute python alternativo.py 126 com Vulkan. Ele fornece os IDs do tokenizador original. A representação de quebras de linha pode diferir.
3. Para Pascal (0), coloque model.safetensors, tokenizer.json e config.json da revisão indicada em work. Em prova execute pascal.py e pascal2.py. A reconstrução em work/infer.py usa duas passagens. Para IPORÉ (164), coloque os pesos e tokenizer.model na pasta prova/pt28 e execute python direto.py 164. São implementações locais que escolhem o maior logit entre os quatro tokens candidatos. Não há garantia de equivalência numérica com runtimes de terceiros.

## Limites e contribuições

A seleção mistura tamanhos, tokenizadores, quantizações, modelos-base e ajustados. Texto puro pode prejudicar modelos que esperam um formato de conversa. Essa prova não avalia geração livre, programação de sistemas, custo de API ou uso de ferramentas. Itens simples, poucos exemplos por área e uma única rotação limitam a generalização. O teste não identifica origem dos pesos, contaminação ou qualidade geral de um laboratório.

As perguntas são públicas. Se forem usadas para melhorar um modelo, a próxima comparação cega deve usar itens inéditos. Para contestar o gabarito ou sugerir correção, abra uma issue com número do item, justificativa e versão avaliada.
