# -*- coding: utf-8 -*-
"""Extrai leis alteradoras citadas nos textos do Planalto e gera resumo por norma."""
import os, re, json, collections
BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TXT = os.path.join(BASE, "fontes-primarias", "legislacao")
p = os.path.join(BASE, "dados", "legislacao_federal_verificacao.json")
data = json.load(open(p, encoding="utf-8"))

OUT = {}
for rec in data:
    slug = rec["slug"]
    tp = os.path.join(TXT, slug + ".txt")
    if not os.path.exists(tp):
        continue
    txt = open(tp, encoding="utf-8").read()
    # capturar "pela Lei nº 14.230, de 2021" etc.
    pat = re.compile(r"(?:Redação dada|Inclu[íi]d[ao]|Revogad[ao]|Alterad[ao]|Vide|Vigência)[^.\n]{0,40}?(?:pela|Pela)?\s*(?:Lei|Emenda Constitucional|Medida Provisória|Decreto)[^.\n]{0,15}?n[º°o]?\s*([\d\.]+)(?:,\s*de\s*(\d{4}))?", re.I)
    refs = collections.Counter()
    for m in pat.finditer(txt):
        num = m.group(1).strip(".")
        yr = m.group(2)
        refs[(num, yr)] += 1
    # tambem capturar "pela Lei nº 14.230/2021" formato barra
    pat2 = re.compile(r"pela\s+(?:Lei|Emenda Constitucional|Medida Provisória)\s*(?:n[º°o]?\s*)?([\d\.]+)\s*[/,]\s*(\d{4})", re.I)
    for m in pat2.finditer(txt):
        refs[(m.group(1).strip("."), m.group(2))] += 1
    # organizar por ano
    by_year = collections.defaultdict(list)
    for (num, yr), c in refs.items():
        if yr and 1988 <= int(yr) <= 2026 and num != "n":
            by_year[int(yr)].append((num, c))
    recent = {str(y): sorted(v) for y, v in sorted(by_year.items()) if y >= 2018}
    years = sorted(by_year)
    OUT[slug] = {
        "max_ano_citado": years[-1] if years else None,
        "leis_por_ano_2018plus": recent,
        "todas_contagens_chave": sorted([(k[0], k[1], c) for k, c in refs.items()], key=lambda x: -(int(x[1]) if x[1] else 0))[:40],
    }
    print("=" * 90)
    print(slug, "| max ano:", OUT[slug]["max_ano_citado"])
    for y, v in recent.items():
        print("   ", y, ":", ", ".join(f"{n}({c})" for n, c in v))

with open(os.path.join(BASE, "dados", "legislacao_alteracoes_extraidas.json"), "w", encoding="utf-8") as f:
    json.dump(OUT, f, ensure_ascii=False, indent=2)
print("SALVO legislacao_alteracoes_extraidas.json")
