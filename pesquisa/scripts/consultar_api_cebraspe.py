import json
import requests

base = 'https://apis.cebraspe.org.br/cebraspe'
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})

for path in ['/eventos', '/eventos/pc_to_26_oficial', '/evento/pc_to_26_oficial', '/concursos/pc_to_26_oficial']:
    try:
        r = s.get(base + path, timeout=30)
        print('PATH', path, 'STATUS', r.status_code, 'CT', r.headers.get('content-type'), 'LEN', len(r.content))
        print(r.text[:400].replace('\n', ' '))
    except Exception as e:
        print('PATH', path, 'ERR', repr(e))
