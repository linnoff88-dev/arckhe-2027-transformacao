# Playbook: construir o Teste dos 30 dias da pasta vazia

Objetivo: um programa pequeno que aponta a sua âncora, marca a parada humana, guarda objeções e registra a sua opinião antes da IA. Python 3, sem dependências.

## Árvore

```
teste-30-dias/
├── kit/teste30.py
├── kit/ficha-30-dias.md
├── kit/exemplo/{falhas.csv, passos-proposta.csv, objecoes.csv}
├── tests/test_teste30.py
└── minhas/              (suas anotações; fora do git)
```

## Diagrama

```
30 dias sem você -> falhas.csv -> ancora -> 1 tarefa -> passos.csv -> pontos
                                                                        |
     conversa com cliente -> objecao -> objecoes            PARE = você confere
                                                                        |
     sua ideia -> antes -> pedir à IA -> rascunho ----------------------+
```

## Passo 1: pasta e exemplos

```bash
mkdir -p teste-30-dias/kit/exemplo teste-30-dias/tests && cd teste-30-dias && git init
echo "minhas/" > .gitignore
```

- `falhas.csv`: `falha,dia,prejuizo,outra_pessoa_resolve,esta_escrito`. Inclua uma falha cara no dia 75: ela não pode virar âncora.
- `passos-proposta.csv`: `passo,chega_ao_cliente,da_para_desfazer`. Inclua um caso de cada marca.
- `objecoes.csv`: `data,tipo,tema,frase,resposta`.

## Passo 2: a âncora

Pedido para o Claude Code ou o Codex:

> Crie `kit/teste30.py` em Python 3, só biblioteca padrão. `ancora falhas.csv` separa as falhas em três grupos: só eu resolvo até o dia 30, outra pessoa resolve, só aparece depois do dia 30. Maior prejuízo primeiro; a primeira do primeiro grupo é a âncora. Avise quando ela não estiver escrita. Coluna faltando, arquivo vazio, número com R$ ou resposta diferente de s/n: explique o erro e saia com 2. Escreva os testes antes, com os meus exemplos.

## Passo 3: a parada

> Acrescente `pontos passos.csv`: chega ao cliente e não dá para desfazer = PARE; só uma das duas = OLHE; nenhuma = SIGA. No fim, diga quantas paradas há.

## Passo 4: objeções

> Acrescente `objecao "frase" --tema x --tipo objecao|motivo|excecao --resposta "y"`, que grava uma linha com data em minhas/objecoes.csv, e `objecoes`, que agrupa por tema sem diferenciar maiúsculas, do mais repetido ao menos, e conta as que estão sem resposta.

## Passo 5: a nota de antes

> Acrescente `antes "ideia" --tarefa x --mudaria y`: recusa ideia que termina em "?" ou tem menos de 8 palavras; senão grava um arquivo novo em minhas/antes/, com data e espaço para o que eu decidi depois. Nunca sobrescreva uma nota.

## Passo 6: testar

```bash
python3 -m unittest discover -s tests
python3 kit/teste30.py ancora kit/exemplo/falhas.csv
python3 kit/teste30.py pontos kit/exemplo/passos-proposta.csv
```

Esperado: `OK`; `SUA ÂNCORA: Promete entrega na semana do feriado e a oficina está fechada`; `1 ponto(s) com parada obrigatória.`

## Passo 7: usar

1. Faça a sua lista de falhas e ache a âncora.
2. Divida a tarefa dela em passos e ponha a parada.
3. Anote uma frase de cliente por dia.
4. Antes de cada decisão, escreva a nota. Depois da resposta da IA, preencha o fim dela.

## Agendamento

Não há timer. Ponha um lembrete mensal na sua agenda para refazer a lista de falhas.

## Limites

O programa não estima prejuízo, não julga se a ideia é boa e não lê conversas de clientes. Ele organiza o que você escreve.
