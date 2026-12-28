# -*- coding: utf-8 -*-
"""Detalha eventos TO e afins para verificar provas disponiveis."""
import json, os, requests, time
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'dados')
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
for slug in ['CBM_TO_22', 'PM_TO_20_QPS', 'PM_TO_20_QPE', 'PC_MG_25_TPAG']:
    r = s.get(f'https://apis.cebraspe.org.br/cebraspe/eventos/{slug}', timeout=60)
    print('=' * 90)
    print(slug, r.status_code)
    if r.status_code != 200:
        continue
    d = r.json()
    print(d.get('eventoNomeCompleto'), '| ano', d.get('eventoAno'))
    for a in (d.get('arquivosGabarito') or []):
        print(' -', a.get('dataArquivo'), '|', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'))
    time.sleep(0.3)
