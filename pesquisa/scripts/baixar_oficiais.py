import hashlib
import os
import time
import requests

os.makedirs('pesquisa/fontes-primarias', exist_ok=True)
base = 'https://cdn.cebraspe.org.br/concursos/pc_to_26_oficial/arquivos/'
files = {
    'edital-oficial-investigador-cebraspe.pdf': '9AA639E159051A4D037572AAB72400EC68C7C5BBDA6A371FFE7E92A2FFC723B6.pdf',
    'edital-oficial-investigador-cebraspe-vlibras.html': '31ABFE8A4EE1987BC98F8682D9454F49596E5FB47A47C97628837949172427A1.html',
}
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0'})

for out, name in files.items():
    url = base + name
    ok = False
    for attempt in range(4):
        try:
            with s.get(url, timeout=90, stream=True) as r:
                print(out, 'status', r.status_code, 'len-hdr', r.headers.get('content-length'))
                if r.status_code != 200:
                    break
                with open('pesquisa/fontes-primarias/' + out, 'wb') as f:
                    for chunk in r.iter_content(65536):
                        if chunk:
                            f.write(chunk)
            size = os.path.getsize('pesquisa/fontes-primarias/' + out)
            print('  saved', size, 'bytes')
            ok = True
            break
        except Exception as e:
            print('  attempt', attempt + 1, 'err', repr(e)[:200])
            time.sleep(2)
    if not ok:
        print('  FAILED', url)

# hashes and compare
for f in ['edital-oficial-investigador-cebraspe.pdf', 'edital-oficial-investigador-gran-mirror.pdf']:
    p = 'pesquisa/fontes-primarias/' + f
    if os.path.exists(p):
        b = open(p, 'rb').read()
        print(f, len(b), hashlib.sha256(b).hexdigest()[:16], b[:8])
