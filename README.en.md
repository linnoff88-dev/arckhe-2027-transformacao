# The 30-Day Test

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![The 30-Day Test](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-2027-transformacao/guia/en/)

## What it is

If a robot took your place for 30 days, what would break? This free kit is for people who already use AI every day and feel that this isn't enough. It helps you find your anchor (the costly failure that only you can fix), mark the step where a person needs to check, keep track of what the customer says, and write down your idea before asking the AI. The test works on paper or in a chat. The program, which is optional, requires Python 3.

## User guide

**https://linnoff88-dev.github.io/arckhe-2027-transformacao/guia/en/**

## Ask your AI

> Read the repository https://github.com/linnoff88-dev/arckhe-2027-transformacao (README and PLAYBOOK.md) and explain to me in plain language what the kit does and what it doesn't do. Don't install or change anything before I say yes. Once I say yes: download it into a folder of mine, run the tests and the three examples, and then interview me, one question at a time, to fill in my failures. Don't make up any failure, amount, or customer.

## How much it costs

The guide and the kit are free, and there is no usage fee. On paper, the test costs nothing. If you ask an AI for help, it uses the limit of the plan you already have (check the price on the official website).

## What's in the kit

This kit helps you find what only you are holding together at work and take care of it every week. For that, you get:

**What the program does** (it responds in Portuguese)
- **Anchor** (`teste30.py ancora`): picks out the failures that only you can fix within 30 days, from the most expensive to the cheapest.
- **Stop points** (`teste30.py pontos`): marks each step of the task PARE (stop), OLHE (look), or SIGA (go).
- **Objection log** (`teste30.py objecao` and `objecoes`): saves the customer's words and shows the most frequent topic.
- **Before note** (`teste30.py antes`): saves your opinion, with the date, before the AI answers.

**What comes with it**
- **[30-day worksheet](kit/ficha-30-dias.md)** (in Portuguese): to do everything on paper, with the prompt for the chat.
- **[Three examples](kit/exemplo/)**: failures, steps of a proposal, and customer objections.
- **Tests** (`tests/`), **[FONTES.md](FONTES.md)** (sources, in Portuguese), and **[PLAYBOOK.md](PLAYBOOK.md)** (in Portuguese).

## Based on

The thesis comes from a video about Sky News's interview with Jack Clark, co-founder of Anthropic (December 15, 2026). The figures come from primary sources, with dates and caveats, in [FONTES.md](FONTES.md) (in Portuguese).

Another view on the same subject: [AI Manager 2027](https://github.com/linnoff88-dev/2027-sobreviver) teaches you to define what "done" means, check the deliverable, and switch AIs.

---

## Technical setup

Python 3, standard library only. No network and no API key. Tested on Linux. On Windows, the command is usually `python` or `py` instead of `python3` (not tested).

```bash
git clone https://github.com/linnoff88-dev/arckhe-2027-transformacao
cd 2027-transformacao
python3 -m unittest discover -s tests
python3 kit/teste30.py ancora kit/exemplo/falhas.csv
python3 kit/teste30.py pontos kit/exemplo/passos-proposta.csv
python3 kit/teste30.py objecoes kit/exemplo/objecoes.csv
```

File columns:

- **failures:** `falha,dia,prejuizo,outra_pessoa_resolve,esta_escrito` (failure, day, loss, someone else can fix it, it is written down). `dia` and `prejuizo` are whole numbers, with no period or R$; the last two are `s` (yes) or `n` (no).
- **steps:** `passo,chega_ao_cliente,da_para_desfazer` (step, reaches the customer, can be undone), using `s` or `n`.

Your notes go into `minhas/`, which git ignores. Exit code: `0` success, `2` invalid file or answer.

The tests cover: an anchor inside and outside the 30 days, a list with no anchor, the three marks, an empty file or one with a wrong column, rejection of a question and of a short sentence, a note that doesn't overwrite another, and grouped topics.

## The process, start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | List the failures from 30 days without you | copy `kit/exemplo/falhas.csv` or use the worksheet (in Portuguese) | 🧠 you |
| 2 | Find the anchor | `python3 kit/teste30.py ancora minhas/falhas.csv` | ⚙️ script |
| 3 | Break the anchor task into steps | copy `kit/exemplo/passos-proposta.csv` | 🧠 you |
| 4 | Mark where a person checks | `python3 kit/teste30.py pontos minhas/passos.csv` | ⚙️ script |
| 5 | Write down what the customer said | `python3 kit/teste30.py objecao "the customer's words" --tema prazo` | 🧠 you |
| 6 | See what comes up most | `python3 kit/teste30.py objecoes` | ⚙️ script |
| 7 | Write your idea before asking | `python3 kit/teste30.py antes "I say we should…" --tarefa proposta --mudaria "…"` | 🧠 you |
| 8 | Ask for critique and a draft | paste your idea into the chat | 🤖 AI |
| 9 | Retake the test in a month | step 1 | 🧠 you |

## License

MIT. Free at [arckhe](https://arckhe).
