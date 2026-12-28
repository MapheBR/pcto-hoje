import re
import requests

url = 'https://www.cebraspe.org.br/concursos/static/js/main.ec8dbc70.chunk.js'
r = requests.get(url, timeout=60, headers={'User-Agent': 'Mozilla/5.0'})
h = r.text
print('STATUS', r.status_code, 'LEN', len(h))
for m in sorted(set(re.findall(r'https?://[^"\'\` ]+', h))):
    if 'api' in m.lower() or 'cebraspe' in m.lower():
        print('URL', m[:200])
for kw in ['concursos/', 'api/', 'fetch(', 'axios', 'baseURL']:
    positions = [m.start() for m in re.finditer(re.escape(kw), h)][:8]
    for pos in positions:
        print(kw, '=>', h[max(0, pos-100):pos+180].replace('\n', ' '))
