#!/usr/bin/env python3
"""Teste dos 30 dias: o que quebraria no seu trabalho se um robô ficasse no seu lugar?

Quatro peças: ancora, pontos, antes, objecao/objecoes. Só Python 3, sem rede e sem chave.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict
from pathlib import Path

TIPOS = ("objecao", "motivo", "excecao")
CAMPOS = ["data", "tipo", "tema", "frase", "resposta"]
MIN_PALAVRAS = 8


def ler(caminho, colunas):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        leitor = csv.DictReader(f)
        faltam = [c for c in colunas if c not in (leitor.fieldnames or [])]
        if faltam:
            raise ValueError(f"{caminho}: falta a coluna {', '.join(faltam)}")
        linhas = list(leitor)
    if not linhas:
        raise ValueError(f"{caminho}: nenhuma linha preenchida")
    return linhas


def sim(linha, coluna):
    valor = (linha[coluna] or "").strip().lower()
    if valor not in ("s", "n"):
        raise ValueError(f"coluna {coluna}: use s ou n (veio '{valor}')")
    return valor == "s"


def inteiro(linha, coluna):
    valor = (linha[coluna] or "").strip()
    if not valor.isdigit():
        raise ValueError(f"coluna {coluna}: use um número inteiro, sem ponto nem R$ (veio '{valor}')")
    return int(valor)


def ancora(linhas):
    """Separa o que só você segura (dentro de 30 dias) do resto. Maior prejuízo primeiro."""
    so_voce, outros, depois = [], [], []
    for linha in linhas:
        item = {"falha": linha["falha"], "dia": inteiro(linha, "dia"), "prejuizo": inteiro(linha, "prejuizo"),
                "escrito": sim(linha, "esta_escrito")}
        outra = sim(linha, "outra_pessoa_resolve")
        destino = depois if item["dia"] > 30 else outros if outra else so_voce
        destino.append(item)
    for grupo in (so_voce, outros, depois):
        grupo.sort(key=lambda i: -i["prejuizo"])
    return so_voce, outros, depois


def ponto(linha):
    """Regra do avião: a pessoa fica onde o erro sai da sua mão e não volta."""
    fora, volta = sim(linha, "chega_ao_cliente"), sim(linha, "da_para_desfazer")
    if fora and not volta:
        return "PARE"
    if fora or not volta:
        return "OLHE"
    return "SIGA"


LEGENDA = {"PARE": "uma pessoa confere antes de seguir", "OLHE": "confira alguns", "SIGA": "a IA pode seguir"}


def antes(tarefa, ideia, duvida, pasta):
    """Guarda o que você pensa ANTES de pedir. Recusa pergunta e frase curta demais."""
    ideia = ideia.strip()
    if ideia.endswith("?"):
        raise ValueError("isto é uma pergunta. Escreva o que VOCÊ acha, mesmo sem certeza")
    if len(ideia.split()) < MIN_PALAVRAS:
        raise ValueError(f"escreva pelo menos {MIN_PALAVRAS} palavras: o que você defende e por quê")
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    agora = datetime.datetime.now()
    arquivo = pasta / f"{agora:%Y-%m-%d-%H%M%S-%f}.md"
    arquivo.write_text(
        f"# {tarefa}\n\nData: {agora:%Y-%m-%d %H:%M}\n\n## O que eu penso, antes da IA\n\n{ideia}\n\n"
        f"## O que me faria mudar de ideia\n\n{duvida}\n\n"
        "## Depois da resposta (preencha à mão)\n\n- A IA trouxe algo que eu não tinha visto:\n"
        "- Onde ela está fraca ou errada:\n- O que eu decidi:\n", encoding="utf-8")
    return arquivo


def anotar(arquivo, tipo, tema, frase, resposta=""):
    arquivo = Path(arquivo)
    novo = not arquivo.exists()
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    with arquivo.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CAMPOS)
        if novo:
            w.writeheader()
        w.writerow(dict(zip(CAMPOS, (datetime.date.today().isoformat(), tipo, tema.strip().lower(), frase, resposta))))


def resumo(linhas):
    """Temas mais repetidos primeiro: [(tema, total, sem_resposta, frases)]"""
    temas = defaultdict(list)
    for linha in linhas:
        temas[linha["tema"].strip().lower()].append(linha)
    saida = [(t, len(ls), sum(not (l["resposta"] or "").strip() for l in ls), [l["frase"] for l in ls])
             for t, ls in temas.items()]
    return sorted(saida, key=lambda s: (-s[1], s[0]))


def mostra_ancora(caminho):
    so_voce, outros, depois = ancora(ler(caminho, ["falha", "dia", "prejuizo", "outra_pessoa_resolve", "esta_escrito"]))
    if so_voce:
        print(f"SUA ÂNCORA: {so_voce[0]['falha']}")
        print("\nSó você resolve, em até 30 dias:")
        for i in so_voce:
            aviso = "" if i["escrito"] else "  <- só na sua cabeça: escreva"
            print(f"  dia {i['dia']:>2}  R$ {i['prejuizo']}  {i['falha']}{aviso}")
    else:
        print("SEM ÂNCORA: nesta lista, nada depende só de você em 30 dias.")
        print("Próximo passo: comece o registro de objeções e refaça o teste em um mês.")
    if outros:
        print("\nOutra pessoa também resolve:")
        for i in outros:
            print(f"  dia {i['dia']:>2}  R$ {i['prejuizo']}  {i['falha']}")
    if depois:
        print("\nSó aparece depois de 30 dias:")
        for i in depois:
            print(f"  dia {i['dia']}  R$ {i['prejuizo']}  {i['falha']}")
    print("\nOs prejuízos são a estimativa que você escreveu, não uma previsão do programa.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Teste dos 30 dias")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("ancora", help="o que só você segura")
    s.add_argument("csv")
    s = sub.add_parser("pontos", help="em que passo uma pessoa confere")
    s.add_argument("csv")
    s = sub.add_parser("antes", help="guarda o que você pensa antes de pedir à IA")
    s.add_argument("ideia")
    s.add_argument("--tarefa", required=True)
    s.add_argument("--mudaria", required=True, help="o que faria você mudar de ideia")
    s.add_argument("--pasta", default="minhas/antes")
    s = sub.add_parser("objecao", help="anota o que o cliente disse")
    s.add_argument("frase")
    s.add_argument("--tema", required=True)
    s.add_argument("--tipo", choices=TIPOS, default="objecao")
    s.add_argument("--resposta", default="")
    s.add_argument("--arquivo", default="minhas/objecoes.csv")
    s = sub.add_parser("objecoes", help="o que mais se repete")
    s.add_argument("arquivo", nargs="?", default="minhas/objecoes.csv")
    a = p.parse_args(argv)
    try:
        if a.cmd == "ancora":
            mostra_ancora(a.csv)
        elif a.cmd == "pontos":
            linhas = ler(a.csv, ["passo", "chega_ao_cliente", "da_para_desfazer"])
            marcas = [ponto(linha) for linha in linhas]
            for n, (linha, marca) in enumerate(zip(linhas, marcas), 1):
                print(f"{n}. {marca}  {linha['passo']}: {LEGENDA[marca]}")
            print(f"\n{marcas.count('PARE')} ponto(s) com parada obrigatória.")
        elif a.cmd == "antes":
            print(f"guardado em {antes(a.tarefa, a.ideia, a.mudaria, a.pasta)}. Agora pode pedir à IA.")
        elif a.cmd == "objecao":
            anotar(a.arquivo, a.tipo, a.tema, a.frase, a.resposta)
            print(f"anotado em {a.arquivo}")
        else:
            for tema, total, sem, frases in resumo(ler(a.arquivo, CAMPOS)):
                print(f"{total}x  {tema}" + (f"  ({sem} sem resposta sua)" if sem else ""))
                for frase in frases:
                    print(f"      “{frase}”")
        return 0
    except (OSError, ValueError) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
