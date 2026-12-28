# -*- coding: utf-8 -*-
"""Lista e filtra eventos encerrados do Cebraspe com potencial policial/seguranca publica."""
import json
import os
import re
import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'dados')
os.makedirs(DADOS, exist_ok=True)

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
r = s.get('https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos/fase/encerrado', timeout=120)
r.raise_for_status()
data = r.json()
with open(os.path.join(DADOS, 'cebraspe_eventos_encerrados.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

evs = []
for grupo in data:
    for e in grupo.get('eventos', []):
        evs.append(e)
print('total eventos encerrados:', len(evs))

KW = re.compile(r'(PC[_ ]|PC/|POL[IÍ]CIA|PF[_ ]|PRF|DELEGADO|AGENTE|ESCRIV|INVESTIGAD|PERITO|POLICIAL|PENAL|SESP|SEJUSP|PM[_ ]|BOMBEIRO|DPF|SENASP|GUARDA|MILITAR|SEGURAN|CIVIL|DPO|POLITEC|IC[_ ]|IML|CRIMINAL|PRISIONAL|PENITENCI)', re.I)
cand = [e for e in evs if KW.search(e.get('eventoNomeAbreviado') or '')]
print('candidatos:', len(cand))
for e in sorted(cand, key=lambda x: (x.get('eventoAno') or 0, x.get('eventoNomeAbreviado') or '')):
    print(f"{e.get('eventoAno')} | {e.get('eventoNomeAbreviado')} | {e.get('eventoURL')} | vagas={e.get('eventoTotalVagas')}")
