# -*- coding: utf-8 -*-
"""Sonda a API do Cebraspe para uma lista de slugs de eventos e resume o que ha
(prova objetiva / gabarito definitivo). Nao grava nada; apenas imprime.
Uso: python questoes_sondar_eventos.py slug1 slug2 ...
"""
import sys
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', 'Accept': 'application/json'})
BASE = 'https://apis.cebraspe.org.br/cebraspe/eventos/'

for slug in sys.argv[1:]:
    try:
        r = s.get(BASE + slug, timeout=30)
    except Exception as e:
        print(f'{slug}: ERRO {e!r}')
        continue
    if r.status_code != 200:
        print(f'{slug}: HTTP {r.status_code}')
        continue
    d = r.json()
    nome = d.get('eventoNomeCompleto') or ''
    editais = d.get('arquivosEdital') or []
    gabs = d.get('arquivosGabarito') or []
    provas = [a for a in editais + gabs if 'PROVA OBJETIVA' in ((a.get('descricaoArquivo') or '').upper())]
    gdef = [a for a in editais + gabs if 'GABARITO' in ((a.get('descricaoArquivo') or '').upper()) and 'DEFINITIVO' in ((a.get('descricaoArquivo') or '').upper())]
    print(f'{slug} | id {d.get("idEvento")} | {nome[:90]} | edital {len(editais)} gab {len(gabs)} | PROVA_OBJ {len(provas)} | GAB_DEF {len(gdef)}')
    for a in provas[:6]:
        print('    PROVA:', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'))
    for a in gdef[:6]:
        print('    GABDEF:', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'))
