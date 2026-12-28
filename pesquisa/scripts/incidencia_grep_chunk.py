# -*- coding: utf-8 -*-
"""Baixa o bundle principal do portal de concursos do Cebraspe e extrai caminhos de API."""
import re
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0'})
js = s.get('https://www.cebraspe.org.br/concursos/static/js/main.ec8dbc70.chunk.js', timeout=90).text
print('LEN', len(js))
urls = set(re.findall(r'["\`](https?://[^"\`]+)["\`]', js))
for u in sorted(urls):
    if 'cebraspe' in u or 'api' in u:
        print('URL:', u)
segs = re.findall(r'[a-zA-Z0-9_/\-]*evento[a-zA-Z0-9_/\-?=&{}$]*', js)
from collections import Counter
for k, v in Counter(segs).most_common(60):
    print('SEG', v, k)
for key in ['listar', 'paginad', 'pesquisar', 'filtro', 'situacao', 'status=']:
    for m in list(re.finditer(key, js, re.I))[:6]:
        print('CTX', key, '::', js[max(0, m.start()-120):m.start()+160].replace('\n', ' '))
