import json
import re
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})

r = s.get('https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial', timeout=30)
print('STATUS', r.status_code)
data = r.json()
print(json.dumps(data, ensure_ascii=False, indent=2)[:6000])

# discover other API routes referenced by the frontend bundle
js = s.get('https://www.cebraspe.org.br/concursos/static/js/main.ec8dbc70.chunk.js', timeout=30).text
print('\n--- API-LIKE PATHS IN JS ---')
paths = set(re.findall(r'["\`]((?:/)?(?:eventos|evento|arquivos|documentos|noticias|concursos)[^"\`]{0,80})["\`]', js))
for p in sorted(paths)[:80]:
    print(p)
print('\n--- apiLink usages ---')
for m in re.finditer(r'apiLink', js):
    seg = js[max(0, m.start()-120):m.start()+220].replace('\n', ' ')
    if 'evento' in seg.lower() or 'arquivo' in seg.lower() or 'document' in seg.lower():
        print(seg)
        print('...')
