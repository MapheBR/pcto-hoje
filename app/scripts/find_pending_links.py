# -*- coding: utf-8 -*-
import re
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36'})

u1 = 'https://www.al.to.leg.br/arquivos/lei_3461-2019_62254.PDF'
r = s.get(u1, timeout=60, verify=False)
print('LEI 3461:', r.status_code, r.headers.get('content-type'), len(r.content), r.content[:5])
if r.status_code == 200 and r.content[:4] == b'%PDF':
    open('pesquisa/fontes-primarias/legislacao/lei_3461_2019.pdf', 'wb').write(r.content)
    import hashlib
    print('salvo lei_3461_2019.pdf sha', hashlib.sha256(r.content).hexdigest()[:16])

for u in ['https://www.to.gov.br/ssp/leis/4od6rsdfgupy', 'https://www.planalto.gov.br/',
          'https://www.gov.br/planalto/pt-br', 'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa',
          'https://www.gov.br/planalto/pt-br/comunicacao', 'https://www.gov.br/planalto/pt-br/publicacoes']:
    try:
        rr = s.get(u, timeout=25, allow_redirects=True)
        print(rr.status_code, '|', rr.url, '|', len(rr.text))
        if rr.status_code == 200:
            links = re.findall(r'href="([^"]+)"[^>]*>([^<]{0,80})<', rr.text)
            hits = [(h, t) for h, t in links if 'reda' in (h + t).lower() or 'manual' in (h + t).lower()]
            for h, t in hits[:8]:
                print('   ', h, '|', t.strip())
    except Exception as e:
        print('ERR', u, repr(e)[:80])
