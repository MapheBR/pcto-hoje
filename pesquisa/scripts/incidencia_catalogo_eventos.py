# -*- coding: utf-8 -*-
"""Cataloga eventos Cebraspe candidatos: cargos, arquivos de gabarito/prova disponiveis."""
import json
import os
import re
import time
import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'dados')

SLUGS = [
    'PC_DF_20_AGENTE', 'PC_DF_19_ESCRIVAO', 'PC_PE_23', 'PC_CE_25_DELEGADO',
    'PC_RJ_21_DELEGADO', 'PC_AL_22_DELEGADO', 'PC_SE_18_DELEGADO', 'PC_GO_16',
    'PC_GO_DELEGADO_16', 'PC_MA_17_APC', 'PC_MA_17_DELEGADO', 'SDS_PE_16_CIVIL',
    'POLITEC_RO_22', 'PRF_21', 'PF_21', 'PRF_18', 'PF_18', 'PM_TO_20_QPPM',
    'DPF_14_AGENTE', 'PC_DF_24_ADM', 'PREF_BOA_VISTA_23_GUARDA',
]

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
out = {}
for slug in SLUGS:
    try:
        r = s.get(f'https://apis.cebraspe.org.br/cebraspe/eventos/{slug}', timeout=60)
        if r.status_code != 200:
            print(slug, 'HTTP', r.status_code)
            continue
        d = r.json()
        gab = d.get('arquivosGabarito') or []
        edi = d.get('arquivosEdital') or []
        print('=' * 100)
        print(slug, '|', d.get('eventoNomeCompleto'), '|', d.get('eventoAno'), '| status', d.get('eventoStatus'))
        cargos = d.get('eventoCargos') or []
        print(' CARGOS:', '; '.join(sorted({(c.get('cargoNome') or c.get('nomeCargo') or str(list(c.keys())[:3])) for c in cargos}))[:600] if cargos else 'n/d')
        print(' GABARITO FILES:', len(gab))
        for a in gab:
            print('   -', a.get('dataArquivo'), '|', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'), '|', a.get('tipoExtensaoArquivo'))
        print(' EDITAL FILES:', len(edi))
        out[slug] = {'detalhe': {k: d.get(k) for k in ['idEvento', 'eventoNomeAbreviado', 'eventoNomeCompleto', 'eventoAno', 'eventoStatus', 'eventoURL']}, 'cargos': cargos, 'arquivosGabarito': gab, 'arquivosEdital': edi}
        time.sleep(0.4)
    except Exception as e:
        print(slug, 'ERR', e)

with open(os.path.join(DADOS, 'catalogo_eventos_cebraspe.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('salvo', len(out))
