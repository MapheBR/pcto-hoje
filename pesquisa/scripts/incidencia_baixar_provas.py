# -*- coding: utf-8 -*-
"""Baixa provas e gabaritos oficiais do Cebraspe (CDN) para a base de incidencia.

Fonte: API publica do Cebraspe -> arquivos em
https://cdn.cebraspe.org.br/concursos/<eventoURL>/arquivos/<nomeArquivo>
"""
import hashlib
import json
import os
import sys
import time
import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'dados')
FONTES = os.path.join(BASE, 'fontes-primarias', 'provas')
os.makedirs(FONTES, exist_ok=True)

# selecao: slug -> lista de descricoes (substring) de provas e gabaritos
SELECAO = {
    'PC_DF_20_AGENTE': ['PROVA OBJETIVA - CONHECIMENTOS BÁSICOS', 'PROVA OBJETIVA - CONHECIMENTOS ESPECÍFICOS',
                        'GABARITO DEFINITIVO - CONHECIMENTOS BÁSICOS', 'GABARITO DEFINITIVO - CONHECIMENTOS ESPECÍFICOS'],
    'PC_DF_19_ESCRIVAO': ['PROVA OBJETIVA', 'GABARITO DEFINITIVO - CONHECIMENTOS BÁSICOS', 'GABARITO DEFINITIVO - CONHECIMENTOS ESPECÍFICOS'],
    'PC_PE_23': ['PROVA OBJETIVA (P1) E GABARITO PRELIMINAR COM JUSTIFICATIVAS - CARGO 1',
                 'PROVA OBJETIVA (P2) E GABARITO PRELIMINAR COM JUSTIFICATIVAS - CARGO 1',
                 'PROVA OBJETIVA (P1) E GABARITO PRELIMINAR COM JUSTIFICATIVAS - CARGO 3',
                 'PROVA OBJETIVA (P2) E GABARITO PRELIMINAR COM JUSTIFICATIVAS - CARGO 3',
                 'GABARITO DEFINITIVO – CONHECIMENTOS BÁSICOS (P1) – CARGO 1',
                 'GABARITO DEFINITIVO – CONHECIMENTOS BÁSICOS (P1) – CARGO 3',
                 'GABARITO DEFINITIVO – CONHECIMENTOS ESPECÍFICOS (P2) – CARGO 1',
                 'GABARITO DEFINITIVO – CONHECIMENTOS ESPECÍFICOS (P2) – CARGO 3'],
    'PC_MA_17_APC': ['CADERNO DE PROVAS - CONHECIMENTOS GERAIS - CARGO 2: INVESTIGADOR DE POLÍCIA',
                     'CADERNO DE PROVAS - CONHECIMENTOS ESPECÍFICOS - CARGO 2: INVESTIGADOR DE POLÍCIA',
                     'GABARITO DEFINITIVO - CONHECIMENTOS GERAIS - CARGO 2: INVESTIGADOR DE POLÍCIA',
                     'GABARITO DEFINITIVO - CONHECIMENTOS ESPECÍFICOS - CARGO 2: INVESTIGADOR DE POLÍCIA'],
    'PC_GO_16': ['Caderno de provas - Conhecimentos Básicos - cargo 1', 'Caderno de provas - Conhecimentos Gerais - cargo 1',
                 'Caderno de provas - Conhecimentos Específicos - cargo 1',
                 'Gabarito Definitivo - Conhecimentos Básicos - cargo 1', 'Gabarito Definitivo - Conhecimentos Gerais - cargo 1',
                 'Gabarito Definitivo - Conhecimentos Específicos - cargo 1'],
    'SDS_PE_16_CIVIL': ['Caderno de prova - Agente de polícia', 'Caderno de prova - Conhecimentos gerais',
                        'Gabarito definitivo - Agente de polícia', 'Gabarito definitivo - Conhecimentos gerais'],
    'POLITEC_RO_22': ['PROVA OBJETIVA - AGENTE DE CRIMINALÍSTICA', 'GABARITO DEFINITIVO - CARGO DE AGENTE'],
    'PC_CE_25_DELEGADO': ['PROVA OBJETIVA', 'GABARITO DEFINITIVO – PROVA OBJETIVA'],
    'PC_RJ_21_DELEGADO': ['PROVA OBJETIVA', 'GABARITO DEFINITIVO'],
    'PC_AL_22_DELEGADO': ['PROVA OBJETIVA – CONHECIMENTOS GERAIS (P1)', 'PROVA OBJETIVA – CONHECIMENTOS ESPECÍFICOS (P2)',
                          'GABARITO DEFINITIVO – CONHECIMENTOS GERAIS (P1)', 'GABARITO DEFINITIVO – CONHECIMENTOS ESPECÍFICOS (P2)'],
    'PC_SE_18_DELEGADO': ['PROVA OBJETIVA - CONHECIMENTOS GERAIS', 'PROVA OBJETIVA - CONHECIMENTOS ESPECÍFICOS',
                          'GABARITO DEFINITIVO - PROVA OBJETIVA - CONHECIMENTOS GERAIS', 'GABARITO DEFINITIVO - PROVA OBJETIVA - CONHECIMENTOS ESPECÍFICOS'],
    'PM_TO_20_QPPM': ['PROVA OBJETIVA', 'GABARITO DEFINITIVO - PROVA OBJETIVA'],
    'CBM_TO_22': ['PROVA OBJETIVA - CARGO 1', 'GABARITO DEFINITIVO - CARGO 1'],
    'PC_MG_25_TPAG': ['PROVA OBJETIVA – EIXO GERAL', 'PROVA OBJETIVA – EIXO LEGISLAÇÃO', 'PROVA OBJETIVA – EIXO ESPECÍFICO',
                      'GABARITO DEFINITIVO – EIXO GERAL', 'GABARITO DEFINITIVO – EIXO LEGISLAÇÃO', 'GABARITO DEFINITIVO – EIXO ESPECÍFICO'],
}

def main():
    cat = json.load(open(os.path.join(DADOS, 'catalogo_eventos_cebraspe.json'), encoding='utf-8'))
    manifest = []
    s = requests.Session()
    s.headers.update({'User-Agent': 'Mozilla/5.0'})
    for slug, filtros in SELECAO.items():
        ev = cat.get(slug)
        if not ev:
            # busca detalhe se nao esta no catalogo
            r = s.get(f'https://apis.cebraspe.org.br/cebraspe/eventos/{slug}', timeout=60)
            ev = {'arquivosGabarito': r.json().get('arquivosGabarito') or []}
        arquivos = ev.get('arquivosGabarito') or []
        for filtro in filtros:
            achados = [a for a in arquivos if filtro.lower() in (a.get('descricaoArquivo') or '').lower()]
            if not achados:
                print('NAO ENCONTRADO:', slug, '|', filtro)
                continue
            # preferir arquivo proprio do evento principal (evitar SUB JUDICE / atualizado quando houver duvida)
            for a in achados:
                desc = a.get('descricaoArquivo') or ''
                if 'SUB JUDICE' in desc.upper():
                    continue
                nome = a.get('nomeArquivo')
                url = f"https://cdn.cebraspe.org.br/concursos/{slug}/arquivos/{nome}"
                dest_dir = os.path.join(FONTES, slug.replace(' ', '_'))
                os.makedirs(dest_dir, exist_ok=True)
                dest = os.path.join(dest_dir, nome.replace('/', '_'))
                if not os.path.exists(dest) or os.path.getsize(dest) < 1000:
                    try:
                        rr = s.get(url, timeout=180)
                        if rr.status_code != 200 or len(rr.content) < 1000:
                            print('FALHA', rr.status_code, url)
                            continue
                        with open(dest, 'wb') as f:
                            f.write(rr.content)
                        time.sleep(0.3)
                    except Exception as e:
                        print('ERRO', url, e)
                        continue
                h = hashlib.sha256(open(dest, 'rb').read()).hexdigest()[:16]
                manifest.append({'slug': slug, 'descricao': desc, 'arquivo': os.path.relpath(dest, os.path.join(BASE, '..')), 'url': url,
                                 'bytes': os.path.getsize(dest), 'sha256_16': h, 'dataArquivo': a.get('dataArquivo')})
                print('OK', slug, '|', desc[:70], '|', os.path.getsize(dest), 'bytes')
    with open(os.path.join(DADOS, 'manifest_provas_baixadas.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print('TOTAL', len(manifest))

if __name__ == '__main__':
    main()
