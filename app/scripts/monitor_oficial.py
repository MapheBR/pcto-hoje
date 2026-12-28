# -*- coding: utf-8 -*-
"""Monitor local de fontes oficiais do PCTO (Cebraspe).
Consulta a API do evento pc_to_26_oficial, compara com o snapshot salvo e grava
novos arquivos (editais/retificações/gabaritos) como avisos PENDENTES em app/data/avisos.json.
Uso: python -X utf8 app/scripts/monitor_oficial.py
"""
import json
import os
from datetime import datetime

import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA = os.path.join(ROOT, 'data')
AVISOS_PATH = os.path.join(DATA, 'avisos.json')
SNAP_PATH = os.path.join(DATA, 'monitor_snapshot.json')
API = 'https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial'

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36', 'Accept': 'application/json'})
r = s.get(API, timeout=30)
r.raise_for_status()
ev = r.json()

files = []
for chave in ('arquivosEdital', 'arquivosGabarito'):
    for a in ev.get(chave) or []:
        files.append({'grupo': chave, 'nome': a.get('nomeArquivo'), 'descricao': a.get('descricaoArquivo'), 'data': a.get('dataArquivo'), 'tipo': a.get('tipoExtensaoArquivo')})
files_sorted = sorted(files, key=lambda x: (x['nome'] or ''))
snap = json.load(open(SNAP_PATH, encoding='utf-8')) if os.path.exists(SNAP_PATH) else {'vistos': [], 'consultado_em': None}
seen = set(snap.get('vistos', []))
avisos = json.load(open(AVISOS_PATH, encoding='utf-8'))
existing_ids = {a['id'] for a in avisos['avisos']}
novos = []
for f in files_sorted:
    if not f['nome'] or f['nome'] in seen:
        continue
    # ignorar primeira carga: só reporta novos após existir snapshot
    if snap.get('consultado_em') is not None:
        aid = 'av-mon-' + ''.join(c for c in f['nome'][:16] if c.isalnum())
        if aid not in existing_ids:
            avisos['avisos'].insert(0, {
                'id': aid,
                'titulo': f"Novo arquivo oficial: {f['descricao'] or f['nome']}",
                'texto': f"Arquivo detectado no evento do Cebraspe em {f['data'] or 'data não informada'} (grupo {f['grupo']}). Valide antes de alterar o plano.",
                'fonte': 'API Cebraspe — monitor local',
                'url': 'https://www.cebraspe.org.br/concursos/pc_to_26_oficial',
                'data': datetime.now().strftime('%Y-%m-%d'),
                'status': 'pendente',
                'tipo': 'monitoramento',
            })
            novos.append(f['nome'])
    seen.add(f['nome'])

snap_out = {
    'consultado_em': datetime.now().astimezone().isoformat(),
    'isInscricaoAberta': ev.get('isInscricaoAberta'),
    'eventoStatus': ev.get('eventoStatus'),
    'vistos': sorted(seen),
    'arquivos': files_sorted,
}
json.dump(snap_out, open(SNAP_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if novos:
    avisos['atualizado_em'] = datetime.now().strftime('%Y-%m-%d')
    json.dump(avisos, open(AVISOS_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Novos avisos pendentes:', novos)
else:
    print('Nenhuma novidade. Snapshot atualizado em', SNAP_PATH)
    print('Status:', ev.get('eventoStatus'), '| inscrição aberta:', ev.get('isInscricaoAberta'), '| arquivos:', len(files_sorted))
