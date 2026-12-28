# -*- coding: utf-8 -*-
import json
import re

m = json.load(open('pesquisa/dados/bancas_manifest_downloads.json', encoding='utf-8'))
print(type(m), len(m) if hasattr(m, '__len__') else '')
if isinstance(m, dict):
    for k, v in list(m.items())[:3]:
        print('KEY', k, '=>', str(v)[:300])
    # tentar listar itens
    items = m.get('downloads') or m.get('arquivos') or m.get('files') or m
else:
    items = m
if isinstance(items, list):
    for it in items:
        print(str(it)[:400])
