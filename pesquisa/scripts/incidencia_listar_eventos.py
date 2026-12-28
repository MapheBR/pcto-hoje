# -*- coding: utf-8 -*-
"""Lista eventos do Cebraspe (abertos e encerrados) via endpoint descoberto no bundle."""
import json
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
for url in [
    'https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos',
    'https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos/fase/Encerrados',
    'https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos/fase/encerrado',
]:
    r = s.get(url, timeout=60)
    print('===', url, r.status_code, len(r.text))
    if r.status_code == 200:
        try:
            d = r.json()
            print(json.dumps(d, ensure_ascii=False)[:1500])
        except Exception as e:
            print('não-json', r.text[:300])
