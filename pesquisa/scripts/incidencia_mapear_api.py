# -*- coding: utf-8 -*-
"""Inspeciona o bundle JS do portal Cebraspe para descobrir endpoints de listagem de eventos."""
import re
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0'})

r = s.get('https://www.cebraspe.org.br/concursos/', timeout=60)
print('STATUS', r.status_code, 'LEN', len(r.text))
scripts = re.findall(r'src="([^"]+\.js)"', r.text)
print('scripts:', scripts)
for sc in scripts:
    url = sc if sc.startswith('http') else 'https://www.cebraspe.org.br' + (sc if sc.startswith('/') else '/concursos/' + sc)
    try:
        js = s.get(url, timeout=90).text
    except Exception as e:
        print(url, 'ERR', e)
        continue
    print('JS', url, len(js))
    for pat in ['/eventos', 'eventos?', 'apiLink', 'listarEventos', 'eventos/listar', 'wsEventos', 'evento/']:
        for m in list(re.finditer(re.escape(pat), js))[:4]:
            seg = js[max(0, m.start()-160):m.start()+200].replace('\n', ' ')
            print('   >>', pat, '::', seg[:360])
    paths = set(re.findall(r'["\`]([a-zA-Z0-9_/\-]*(?:eventos|concursos)[a-zA-Z0-9_/\-?=&]*)["\`]', js))
    print('   paths:', sorted(paths)[:80])
