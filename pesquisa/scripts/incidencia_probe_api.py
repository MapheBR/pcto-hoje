# -*- coding: utf-8 -*-
"""Sonda a API do Cebraspe para localizar eventos/provas de concursos análogos."""
import json
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})

for slug in ['pc_to_26_oficial', 'pc_ma_26_investigador', 'pc_pe_26']:
    try:
        r = s.get(f'https://apis.cebraspe.org.br/cebraspe/eventos/{slug}', timeout=30)
        print('===', slug, r.status_code)
        if r.status_code == 200:
            d = r.json()
            print('keys:', list(d.keys())[:60])
            for k in d:
                if 'arquivo' in k.lower() or 'prova' in k.lower() or 'gabarito' in k.lower():
                    v = d[k]
                    print(k, '->', json.dumps(v, ensure_ascii=False)[:500])
    except Exception as e:
        print(slug, 'ERR', e)

# tenta listagem de eventos
for url in [
    'https://apis.cebraspe.org.br/cebraspe/eventos',
    'https://apis.cebraspe.org.br/cebraspe/eventos?status=Encerrado',
    'https://apis.cebraspe.org.br/cebraspe/eventos/?pagina=1',
]:
    try:
        r = s.get(url, timeout=30)
        print('===', url, r.status_code, r.text[:400].replace('\n', ' '))
    except Exception as e:
        print(url, 'ERR', e)
