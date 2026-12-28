import os
import time
import requests

url = 'https://cdn.cebraspe.org.br/concursos/pc_to_26_oficial/arquivos/31ABFE8A4EE1987BC98F8682D9454F49596E5FB47A47C97628837949172427A1.html'
out = 'pesquisa/fontes-primarias/edital-oficial-investigador-cebraspe-vlibras.html'
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'text/html,*/*', 'Accept-Encoding': 'identity'})

chunks = []
pos = 0
total = None
for attempt in range(12):
    headers = {'Range': f'bytes={pos}-'}
    try:
        with s.get(url, headers=headers, timeout=30, stream=True) as r:
            if total is None:
                cr = r.headers.get('content-range')
                print('status', r.status_code, 'content-range', cr, 'len', r.headers.get('content-length'))
                if cr and '/' in cr:
                    total = int(cr.split('/')[-1])
            got = 0
            for c in r.iter_content(8192):
                if c:
                    buf = c
                    chunks.append(buf)
                    got += len(buf)
                    pos += len(buf)
        print('attempt', attempt, 'pos', pos, 'total', total)
        if total and pos >= total:
            break
    except Exception as e:
        print('attempt', attempt, 'err', repr(e)[:120], 'pos', pos)
        time.sleep(1)
    if total and pos >= total:
        break

data = b''.join(chunks)
with open(out, 'wb') as f:
    f.write(data)
print('wrote', len(data), 'bytes')
