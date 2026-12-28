# -*- coding: utf-8 -*-
import json, os, re, sys
BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
p = os.path.join(BASE, "dados", "legislacao_federal_verificacao.json")
data = json.load(open(p, encoding="utf-8"))
for r in data:
    print("=" * 100)
    print(r["slug"], "|", r["rotulo"])
    print("URL:", r["url_usada"], "| bytes:", r["bytes"], "| enc:", r["encoding"])
    print("HEADER_DETECTADO:", repr(r["header_norm"]))
    print("EMENTA:", r["ementa"])
    print("MARCADORES:", r["marcadores"])
    print("INICIO:")
    print(r["trecho_inicial"])
