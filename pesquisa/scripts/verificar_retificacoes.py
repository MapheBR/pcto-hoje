# -*- coding: utf-8 -*-
"""Consulta a API do Cebraspe e salva snapshot datado do evento pc_to_26_oficial.
Uso: python -X utf8 pesquisa/scripts/verificar_retificacoes.py
"""
import json
import os
import sys
from datetime import datetime

import requests

BASE = 'https://apis.cebraspe.org.br/cebraspe'
EVENTO = 'pc_to_26_oficial'
OUT_DIR = 'pesquisa/fontes-primarias'
os.makedirs(OUT_DIR, exist_ok=True)

s = requests.Session()
s.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
})

url = f'{BASE}/eventos/{EVENTO}'
r = s.get(url, timeout=30)
print('GET', url, '->', r.status_code)
dados = r.json() if r.status_code == 200 else None

snap = {
    'consultado_em': datetime.now().astimezone().isoformat(),
    'url': url,
    'status_http': r.status_code,
    'evento': dados,
}
out = os.path.join(OUT_DIR, 'api-evento-snapshot.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(snap, f, ensure_ascii=False, indent=2)
print('Snapshot salvo em', out)

if dados:
    # imprime campos resumidos e listas de arquivos
    for k in ('idEvento', 'titulo', 'status', 'isInscricaoAberta', 'dataInicioInscricao', 'dataFimInscricao', 'vagas', 'salario', 'taxaInscricao'):
        if k in dados:
            print(f'{k}: {dados[k]!r}')
    for chave in ('arquivosEdital', 'arquivosGabarito', 'arquivosDocumentos', 'arquivosRetificacao', 'arquivosComunicados'):
        if chave in dados:
            print(f'\n{chave} ({len(dados[chave]) if isinstance(dados[chave], list) else type(dados[chave]).__name__}):')
            if isinstance(dados[chave], list):
                for a in dados[chave]:
                    if isinstance(a, dict):
                        print('  -', {k: a.get(k) for k in ('titulo', 'descricao', 'nome', 'data', 'dataPublicacao', 'url', 'arquivo') if k in a})
                    else:
                        print('  -', a)
    # quaisquer outras chaves relevantes
    outras = [k for k in dados if any(x in k.lower() for x in ('arquivo', 'retific', 'comunic', 'document', 'edital', 'gabarit', 'noticia'))]
    print('\nChaves relacionadas a arquivos/documentos:', outras)
else:
    print('Falha ao obter JSON:', r.text[:500])
