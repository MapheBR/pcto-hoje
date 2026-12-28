# -*- coding: utf-8 -*-
"""Lista arquivos de edital/gabarito do JSON da API do Cebraspe salvo por questoes_api_cebraspe.py.
Uso: python questoes_listar_arquivos.py <slug> [padrao]
"""
import json
import sys

slug = sys.argv[1]
padrao = sys.argv[2].lower() if len(sys.argv) > 2 else ''
p = f'pesquisa/fontes-primarias/provas/_api_{slug}.json'
data = json.load(open(p, encoding='utf-8'))
base = f'https://cdn.cebraspe.org.br/concursos/{slug}/arquivos/'
for grupo in ('arquivosEdital', 'arquivosGabarito'):
    print('=' * 20, grupo, len(data.get(grupo) or []))
    for a in data.get(grupo) or []:
        desc = a.get('descricaoArquivo') or ''
        nome = a.get('nomeArquivo') or ''
        dt = a.get('dataArquivo') or ''
        if padrao and padrao not in (desc + ' ' + nome).lower():
            continue
        print(f'- [{dt}] {desc} | {nome} | {base}{nome}')
