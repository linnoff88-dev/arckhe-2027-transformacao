# Teste dos 30 dias

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Teste dos 30 dias](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-2027-transformacao/guia/)

## O que é

Se um robô ficasse 30 dias no seu lugar, o que quebraria? Este kit gratuito é para quem já usa IA todo dia e sente que isso não basta. Ele ajuda você a achar a sua âncora (a falha cara que só você resolve), marcar o passo em que uma pessoa precisa conferir, guardar o que o cliente diz e escrever a sua ideia antes de pedir à IA. O teste funciona no papel ou no chat. O programa, opcional, precisa de Python 3.

## Guia de uso

**https://linnoff88-dev.github.io/arckhe-2027-transformacao/guia/**

## Peça para a sua IA

> Leia o repositório https://github.com/linnoff88-dev/arckhe-2027-transformacao (README e PLAYBOOK.md) e me explique em linguagem simples o que o kit faz e o que não faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe numa pasta minha, rode os testes e os três exemplos, e depois me entreviste, uma pergunta por vez, para preencher as minhas falhas. Não invente falha, valor nem cliente.

## Quanto custa

O guia e o kit são grátis e não há cobrança por uso. No papel, o teste não gasta nada. Se você pedir ajuda a uma IA, ela usa o limite do plano que você já tem (confira o preço no site oficial).

## O que vem no kit

Este kit serve para você achar o que só você segura no trabalho e cuidar disso toda semana. Para isso, você recebe:

**O que o programa faz**
- **Âncora** (`teste30.py ancora`): separa as falhas que só você resolve em 30 dias, da mais cara para a mais barata.
- **Pontos de parada** (`teste30.py pontos`): marca PARE, OLHE ou SIGA em cada passo da tarefa.
- **Registro de objeções** (`teste30.py objecao` e `objecoes`): guarda a frase do cliente e mostra o tema que mais se repete.
- **Nota de antes** (`teste30.py antes`): guarda a sua opinião com data, antes da resposta da IA.

**O que vem junto**
- **[Ficha dos 30 dias](kit/ficha-30-dias.md)**: para fazer tudo no papel, com o pedido para o chat.
- **[Três exemplos](kit/exemplo/)**: falhas, passos de uma proposta e objeções de clientes.
- **Testes** (`tests/`), **[FONTES.md](FONTES.md)** e **[PLAYBOOK.md](PLAYBOOK.md)**.

## Baseado em

A tese é a de um vídeo sobre a entrevista de Jack Clark, cofundador da Anthropic, à Sky News (15/12/2026). Os números vêm das fontes primárias, com data e ressalva, em [FONTES.md](FONTES.md).

Outra visão do mesmo assunto: [Gestor de IA 2027](https://github.com/linnoff88-dev/arckhe-2027-sobreviver) ensina a dizer o que é pronto, conferir a entrega e trocar de IA.

---

## Instalação técnica

Python 3, só biblioteca padrão. Sem rede e sem chave de API. Testado em Linux. No Windows, o comando costuma ser `python` ou `py` no lugar de `python3` (não testado).

```bash
git clone https://github.com/linnoff88-dev/arckhe-2027-transformacao
cd 2027-transformacao
python3 -m unittest discover -s tests
python3 kit/teste30.py ancora kit/exemplo/falhas.csv
python3 kit/teste30.py pontos kit/exemplo/passos-proposta.csv
python3 kit/teste30.py objecoes kit/exemplo/objecoes.csv
```

Colunas dos arquivos:

- **falhas:** `falha,dia,prejuizo,outra_pessoa_resolve,esta_escrito`. `dia` e `prejuizo` são números inteiros, sem ponto nem R$; as duas últimas são `s` ou `n`.
- **passos:** `passo,chega_ao_cliente,da_para_desfazer` (`s` ou `n`).

As suas anotações vão para `minhas/`, que o git ignora. Código de saída: `0` certo, `2` arquivo ou resposta inválida.

Os testes cobrem: âncora dentro e fora dos 30 dias, lista sem âncora, as três marcas, arquivo vazio ou com coluna errada, pergunta e frase curta recusadas, nota que não sobrescreve outra e temas agrupados.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Listar as falhas de 30 dias sem você | copiar `kit/exemplo/falhas.csv` ou usar a ficha | 🧠 você |
| 2 | Achar a âncora | `python3 kit/teste30.py ancora minhas/falhas.csv` | ⚙️ script |
| 3 | Dividir a tarefa da âncora em passos | copiar `kit/exemplo/passos-proposta.csv` | 🧠 você |
| 4 | Marcar onde uma pessoa confere | `python3 kit/teste30.py pontos minhas/passos.csv` | ⚙️ script |
| 5 | Anotar o que o cliente disse | `python3 kit/teste30.py objecao "a frase" --tema prazo` | 🧠 você |
| 6 | Ver o que mais se repete | `python3 kit/teste30.py objecoes` | ⚙️ script |
| 7 | Escrever a sua ideia antes de pedir | `python3 kit/teste30.py antes "eu defendo…" --tarefa proposta --mudaria "…"` | 🧠 você |
| 8 | Pedir crítica e rascunho | colar a ideia no chat | 🤖 IA |
| 9 | Refazer o teste em um mês | passo 1 | 🧠 você |

## Licença

MIT. Grátis no [arckhe](https://github.com/linnoff88-dev/arckhe-2027-transformacao).
