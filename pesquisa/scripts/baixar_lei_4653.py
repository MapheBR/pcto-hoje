# -*- coding: utf-8 -*-
import hashlib
import os

import requests

url = 'https://www.al.to.leg.br/arquivos/lei_4653-2025_74383.PDF'
out = 'pesquisa/fontes-primarias/legislacao/lei_4653_2025.pdf'
os.makedirs(os.path.dirname(out), exist_ok=True)
r = requests.get(url, timeout=60, headers={'User-Agent': 'Mozilla/5.0'})
print(r.status_code, len(r.content), r.headers.get('content-type'))
if r.status_code == 200 and r.content[:4] == b'%PDF':
    open(out, 'wb').write(r.content)
    print('salvo', out, hashlib.sha256(r.content).hexdigest()[:16])
else:
    print('falha; primeiros bytes', r.content[:80])
