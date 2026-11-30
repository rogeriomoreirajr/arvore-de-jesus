"""Gera versiculos.js (NVI) com os versículos citados em data.js.

Uso: python scripts/gerar_versiculos.py
Fonte do texto: https://github.com/MaatheusGois/bible (versions/pt-br/nvi.json)
"""
import json
import re
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTE = "https://raw.githubusercontent.com/MaatheusGois/bible/main/versions/pt-br/nvi.json"
ALIAS = {"I Samuel": "1 Samuel", "Salmo": "Salmos"}


def carregar_biblia():
    with urllib.request.urlopen(FONTE) as r:
        livros = json.loads(r.read().decode("utf-8-sig"))
    return {l["name"]: l["chapters"] for l in livros}


def carregar_referencias():
    txt = (RAIZ / "data.js").read_text(encoding="utf-8")
    dados = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
    refs = []
    for dia in dados["days"]:
        for r in dia["references"]:
            if r not in refs:
                refs.append(r)
    return refs


def intervalo(s):
    a, _, b = s.partition("-")
    return range(int(a), int(b or a) + 1)


def resolver(ref, biblia):
    """Devolve [[cap, verso, texto], ...] ou None se a referência não for suportada."""
    livro, resto = re.match(r"^(.+?)\s+(\d.*)$", ref).groups()
    livro = ALIAS.get(livro, livro)
    caps = biblia[livro]
    saida = []
    if ":" not in resto:
        # capítulo inteiro; listas/intervalos de capítulos ficam sem texto (muito longos)
        if "," in resto or "-" in resto:
            return None
        c = int(resto)
        return [[c, v, t] for v, t in enumerate(caps[c - 1], 1)]
    cap = None
    for seg in (s.strip() for s in resto.split(",")):
        if ":" in seg:
            c, _, seg = seg.partition(":")
            cap = int(c)
        seg = seg.rstrip("ab")  # "29b" -> versículo 29 inteiro
        for v in intervalo(seg):
            saida.append([cap, v, caps[cap - 1][v - 1]])
    return saida


def main():
    biblia = carregar_biblia()
    resultado, sem_texto, erros = {}, [], []
    for ref in carregar_referencias():
        try:
            vs = resolver(ref, biblia)
        except (KeyError, IndexError) as e:
            erros.append(ref)
            continue
        if vs is None:
            sem_texto.append(ref)
        else:
            resultado[ref] = vs
    corpo = json.dumps(resultado, ensure_ascii=False, separators=(",", ":"))
    (RAIZ / "versiculos.js").write_text(
        "// Texto bíblico: Nova Versão Internacional (NVI). Gerado por scripts/gerar_versiculos.py\n"
        "window.VERSICULOS = " + corpo + ";\n", encoding="utf-8")
    print(f"{len(resultado)} referências com texto, {sum(map(len, resultado.values()))} versículos")
    print("sem texto (vários capítulos):", sem_texto)
    print("erros (referência inexistente na NVI):", erros)


main()
