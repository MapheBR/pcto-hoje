# -*- coding: utf-8 -*-
"""Extrai refs de alteracao (texto achatado) e faz buscas contextuais."""
import os, re, sys, collections
BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TXT = os.path.join(BASE, "fontes-primarias", "legislacao")

def load(slug):
    t = open(os.path.join(TXT, slug + ".txt"), encoding="utf-8").read()
    return re.sub(r"\s+", " ", t)

def refs(slug, year_min=2022):
    flat = load(slug)
    # notas de alteracao imediatamente ligadas a lei/EC/MP/decreto
    pat = re.compile(r"(Reda[çc][ãa]o dada|Inclu[íi]d[ao]|Revogad[ao]|Alterad[ao]|Acrescid[ao]|Renumerad[ao])\s+pel[ao]\s+(Lei(?:\s+Complementar)?|Emenda Constitucional|Medida Provis[óo]ria|Decreto(?:-Lei)?)\s*n[º°o]?\s*([\d\.]+)(?:,\s*de\s*[^)]{0,40}?(\d{4}))?", re.I)
    c = collections.Counter()
    for m in pat.finditer(flat):
        num = m.group(3).strip(".")
        yr = m.group(4)
        if yr and int(yr) >= year_min:
            c[(m.group(2).title().replace("Medida Provisoria", "Medida Provisória"), num, yr)] += 1
    # tambem "pela Lei nº 14.230/2021" ou "Lei nº 14.230, de 2021"
    pat2 = re.compile(r"(?:Lei(?:\s+Complementar)?|Emenda Constitucional|Medida Provis[óo]ria)\s*n[º°o]?\s*([\d\.]+)\s*(?:,|/)\s*de?\s*(\d{4})", re.I)
    veto = set()
    for m in pat2.finditer(flat):
        yr = int(m.group(2))
        if yr >= year_min and (m.group(1), yr) not in {(n, int(y)) for (_, n, y) in c}:
            veto.add((m.group(1).strip("."), yr))
    return c, sorted(veto, key=lambda x: (-x[1], x[0]))

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "refs":
        for slug in sys.argv[2:]:
            c, other = refs(slug)
            print("=" * 80)
            print("REFS DE ALTERACAO (>=2022):", slug)
            for (tipo, num, yr), n in sorted(c.items(), key=lambda x: (-int(x[0][2]), x[0][1])):
                print(f"  {tipo} {num}/{yr}  x{n}")
            print("  OUTRAS CITACOES (>=2022, sem nota de alteracao):", ", ".join(f"{n}/{y}" for n, y in other[:60]))
    elif mode == "busca":
        slug = sys.argv[2]
        flat = load(slug)
        for term in sys.argv[3:]:
            print("### BUSCA:", term, "em", slug)
            for m in re.finditer(re.escape(term), flat, re.I):
                a = max(0, m.start() - 260); b = min(len(flat), m.end() + 300)
                print(" ...", flat[a:b], "...")
                print(" ---")
