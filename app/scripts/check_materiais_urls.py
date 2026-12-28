# -*- coding: utf-8 -*-
import json
import requests

m = json.load(open('app/data/materiais.json', encoding='utf-8'))
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'})
seen = {}
for r in m['recursos']:
    u = r.get('url')
    if not u:
        print('SEM URL |', r['status'], '|', r['titulo'])
        continue
    if u in seen:
        continue
    try:
        resp = s.get(u, timeout=25, allow_redirects=True)
        seen[u] = resp.status_code
        if resp.status_code != 200:
            print('STATUS', resp.status_code, '|', r['status'], '|', u)
    except Exception as e:
        seen[u] = 'ERR'
        print('ERRO', repr(e)[:80], '|', u)
print('Verificados:', len(seen), '| não-200:', sum(1 for v in seen.values() if v != 200))
