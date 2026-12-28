# -*- coding: utf-8 -*-
"""Indexa itens do edital oficial por página (p01..p68) e gera mapa item->página.
Uso: $env:PYTHONIOENCODING='utf-8'; python pesquisa/scripts/edital_indexar_itens.py > pesquisa/dados/edital-mapa-itens.txt
"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
PAGINAS = BASE / "fontes-primarias" / "edital-oficial-paginas"

# padrão de início de item: número seguido de espaço e texto (ex.: "5.2.5.1 Os candidatos...")
item_re = re.compile(r"(?m)^\s*(\d{1,2}(?:\.\d{1,2}){0,6})\s+([A-ZÀ-Ú“(][^\n]{0,80})")

mapa = {}
for i in range(1, 69):
    p = PAGINAS / f"p{i:02d}.txt"
    txt = p.read_text(encoding="utf-8")
    for m in item_re.finditer(txt):
        item = m.group(1)
        if item not in mapa:
            mapa[item] = (i, m.group(2).strip()[:70])

def sort_key(item):
    return tuple(int(x) for x in item.split("."))

for item in sorted(mapa, key=sort_key):
    pg, trecho = mapa[item]
    print(f"{item:15s} p.{pg:02d}  {trecho}")

print("\n--- Itens de primeiro nível (capítulos) ---")
for item in sorted([k for k in mapa if "." not in k], key=int):
    pg, trecho = mapa[item]
    print(f"{item:>3s} p.{pg:02d}  {trecho}")

# checagem de páginas-chave
print("\n--- Páginas de marcos ---")
marcos = ["ANEXO I", "ANEXO II", "ANEXO III", "ANEXO IV", "CRONOGRAMA PREVISTO"]
for i in range(1, 69):
    txt = (PAGINAS / f"p{i:02d}.txt").read_text(encoding="utf-8")
    for mar in marcos:
        if mar in txt:
            print(f"{mar} -> p.{i:02d}")
