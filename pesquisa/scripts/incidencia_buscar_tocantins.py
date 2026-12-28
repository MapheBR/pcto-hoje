# -*- coding: utf-8 -*-
import json, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'dados')
data = json.load(open(os.path.join(DADOS, 'cebraspe_eventos_encerrados.json'), encoding='utf-8'))
evs = [e for g in data for e in g.get('eventos', [])]
print('TODOS', len(evs))
for e in evs:
    n = (e.get('eventoNomeAbreviado') or '').upper()
    if re.search(r'TOCANTINS|\bTO\b|_TO_|TO_20|PMTO|PC ?TO|SSP.*TO', n):
        print(e.get('eventoAno'), '|', e.get('eventoNomeAbreviado'), '|', e.get('eventoURL'))
print('--- POLICIA / SEGURANCA ampliado ---')
for e in evs:
    n = (e.get('eventoNomeAbreviado') or '').upper()
    if re.search(r'POL[IÍ]C|PC[_/ ]|POLICIAL|SEGUR|SESP|SEJUSP|SSP', n):
        print(e.get('eventoAno'), '|', e.get('eventoNomeAbreviado'), '|', e.get('eventoURL'))
