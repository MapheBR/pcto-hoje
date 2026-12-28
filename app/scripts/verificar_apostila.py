# -*- coding: utf-8 -*-
"""Verifica a procedência da apostila:
1) baixa cada URL de fonte oficial citada nos 123 tópicos;
2) confere se o documento contém trechos-âncora das afirmações centrais;
3) grava pesquisa/dados/verificacao_apostila.json.

Uso: python -X utf8 app/scripts/verificar_apostila.py
"""
import html
import json
import os
import re
import time
import unicodedata

import requests

BASE = os.path.dirname(__file__)
APOSTILA = os.path.join(BASE, '..', 'data', 'apostila.json')
OUT = os.path.join(BASE, '..', '..', 'pesquisa', 'dados', 'verificacao_apostila.json')

S = requests.Session()
S.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/pdf,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.7',
})

# trechos-âncora (texto normalizado sem acento) por URL
CHECKS = {
    'pc_to_26_oficial/arquivos/': ['19.2', 'oficial investigador', '323', '25/4/2027', '7.917,97'],
    'constituicao/constituicao.htm': ['art. 5', 'art. 37', 'art. 60', 'art. 144', 'seguranca publica', 'art. 144-a', 'policias municipais'],
    'del2848compilado.htm': ['art. 1', 'art. 121', 'art. 155', 'art. 154-a', 'art. 312'],
    'del3689compilado.htm': ['art. 158-a', 'art. 226', 'art. 310', 'art. 319'],
    'l14735.htm': ['art. 1', 'art. 20', 'art. 27', 'oficial investigador'],
    'lei_4653-2025_74383.pdf': ['art. 2', 'oficial investigador de policia', '1.903', 'art. 7'],
    'lei_3461-2019_62254.pdf': ['art. 2', 'art. 4', 'oficial investigador'],
    'manual-de-redacao.pdf': ['manual de redacao', 'clareza', 'concisao'],
    'l12965.htm': ['art. 9', 'art. 13', 'art. 15', '1 (um) ano', '6 (seis) meses'],
    'l13709.htm': ['art. 4', 'seguranca publica', 'art. 7', 'controlador'],
    'l12737.htm': ['art. 154-a', 'dispositivo informatico'],
    'l14133.htm': ['art. 1', 'dialogo competitivo', 'pregao'],
    'l8429.htm': ['art. 1', 'dolo', 'art. 11'],
    'l9784.htm': ['art. 2', 'art. 50', 'motivacao'],
    'l8072.htm': ['art. 1', 'hediondos', 'anistia', 'tortura', 'dominio social estruturado'],
    'l7716.htm': ['art. 1', 'racismo', 'art. 20'],
    'l13869.htm': ['art. 1', 'abuso de autoridade', 'capricho'],
    'l9455.htm': ['art. 1', 'tortura', 'inafiancavel', 'violencia domestica'],
    'l8069.htm': ['art. 2', 'art. 112', 'protecao integral'],
    'l12850.htm': ['art. 1', 'organizacao criminosa', '4 (quatro) ou mais'],
    'l9503compilado.htm': ['art. 302', 'art. 306', 'art. 309'],
    'l11340.htm': ['art. 5', 'art. 22', 'art. 24-a', 'violencia domestica'],
    'l11343.htm': ['art. 28', 'art. 33', 'art. 44'],
    'l14344.htm': ['art. 1', 'violencia domestica', 'crianca'],
    'l9605.htm': ['art. 3', 'art. 29', 'art. 54'],
    'l10.826.htm': ['art. 14', 'art. 15', 'art. 17'],
    'l12852.htm': ['art. 1', 'jovem', '15 (quinze) e 29'],
    'l7960.htm': ['art. 1', '5 (cinco) dias', 'prisao temporaria'],
    'l9099.htm': ['art. 61', 'art. 76', 'art. 89'],
    'l12830.htm': ['art. 2', 'delegado de policia', 'indiciamento'],
    'd7037.htm': ['pndh-3', 'educacao em direitos humanos', 'seguranca publica'],
    'normas-brasileiras-de-contabilidade': ['nbc', 'contabilidade'],
}

# fallback: se a URL tiver query/redirect, o check é pelo trecho da chave
def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'\s+', ' ', s).lower()


def fetch(url):
    last = None
    for attempt in range(3):
        try:
            r = S.get(url, timeout=40, allow_redirects=True)
            if r.status_code == 200:
                return r
            last = f'HTTP {r.status_code}'
        except Exception as e:
            last = f'{type(e).__name__}: {str(e)[:90]}'
        time.sleep(1.5 + attempt)
    raise RuntimeError(last)


def extract_text(resp):
    ctype = (resp.headers.get('content-type') or '').lower()
    if 'pdf' in ctype or resp.content[:4] == b'%PDF':
        import pymupdf
        doc = pymupdf.open(stream=resp.content, filetype='pdf')
        return '\n'.join(p.get_text() for p in doc)
    enc = resp.apparent_encoding or resp.encoding or 'utf-8'
    try:
        doc = resp.content.decode(enc, errors='ignore')
    except Exception:
        doc = resp.content.decode('utf-8', errors='ignore')
    doc = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', doc)
    doc = re.sub(r'(?is)<[^>]+>', ' ', doc)
    return re.sub(r'\s+', ' ', html.unescape(doc))


RECENTES = [
    ('Lei 15.358/2026 — Marco Legal do Combate ao Crime Organizado', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15358.htm', ['dominio social estruturado', 'organizacao criminosa ultraviolenta', '24 de marco de 2026']),
    ('Lei 15.410/2026 — altera a Lei de Tortura', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15410.htm', ['9.455', 'violencia domestica', 'tortura']),
    ('Lei 15.245/2025 — altera a Lei 12.850/2013', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15245.htm', ['12.850', '21-a', 'organizacao criminosa']),
    ('Lei 15.383/2026 — monitoração eletrônica na Lei Maria da Penha', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15383.htm', ['11.340', 'monitoracao eletronica']),
    ('Lei 15.384/2026 — violência vicária na Lei Maria da Penha', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15384.htm', ['11.340', 'violencia vicaria']),
    ('Lei 15.438/2026 — altera o CPP e a Lei Maria da Penha', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15438.htm', ['3.689', '12 (doze) meses', '11.340']),
]


def main():
    data = json.load(open(APOSTILA, encoding='utf-8'))
    urls = {}
    for cap in data['capitulos']:
        for sec in cap['secoes']:
            urls.setdefault(sec['fonte_url'], []).append(sec['topico_id'])
    results = []
    for i, (url, topicos) in enumerate(urls.items(), 1):
        key = next((k for k in CHECKS if k in url.lower()), None)
        rec = {'url': url, 'topicos': topicos}
        try:
            r = fetch(url)
            txt = norm(extract_text(r))
            rec['status'] = r.status_code
            rec['content_type'] = (r.headers.get('content-type') or '').split(';')[0]
            rec['bytes'] = len(r.content)
            rec['final_url'] = r.url
            if key:
                checks = CHECKS[key]
                ok = [c for c in checks if norm(c) in txt]
                rec['checks_esperados'] = checks
                rec['checks_ok'] = ok
                rec['checks_falhos'] = [c for c in checks if c not in ok]
                rec['checks_status'] = 'OK' if not rec['checks_falhos'] else 'REVISAR'
            else:
                rec['checks_status'] = 'SEM_CHECKS'
            print(f'[{i}/{len(urls)}] {rec["status"]} {rec["bytes"]:>9} {rec["checks_status"]:9} {url}  ({len(topicos)} tópicos)')
            if rec.get('checks_falhos'):
                print('      FALHOU:', rec['checks_falhos'])
        except Exception as e:
            rec['erro'] = str(e)
            if 'ibge.gov.br' in url and 'HTTP 403' in str(e):
                rec['status'] = 403
                rec['checks_status'] = 'ACESSO_MANUAL'
                print(f'[{i}/{len(urls)}] 403 ACESSO_MANUAL {url}')
            else:
                rec['status'] = 'ERRO'
                rec['checks_status'] = 'ERRO'
                print(f'[{i}/{len(urls)}] ERRO {url} -> {e}')
        results.append(rec)
        time.sleep(1.2)

    # Leis de 2025/2026 citadas na apostila (atualização legislativa)
    recentes_out = []
    print('\nLeis recentes (2025/2026):')
    for nome, url, checks in RECENTES:
        rec = {'nome': nome, 'url': url}
        try:
            r = fetch(url)
            txt = norm(extract_text(r))
            rec['status'] = r.status_code
            rec['checks_esperados'] = checks
            rec['checks_falhos'] = [c for c in checks if norm(c) not in txt]
            rec['checks_status'] = 'OK' if not rec['checks_falhos'] else 'REVISAR'
            print(f'  {rec["status"]} {rec["checks_status"]:8} {nome}')
        except Exception as e:
            rec['status'] = 'ERRO'; rec['erro'] = str(e); rec['checks_status'] = 'ERRO'
            print(f'  ERRO {nome}: {e}')
        recentes_out.append(rec)
        time.sleep(1.2)

    out = {
        'gerado_em': '2026-12-28',
        'apostila': 'app/data/apostila.json',
        'topicos': sum(len(c['secoes']) for c in data['capitulos']),
        'urls_unicas': len(urls),
        'urls_ok': sum(1 for x in results if x.get('status') == 200),
        'urls_acesso_manual': sum(1 for x in results if x.get('checks_status') == 'ACESSO_MANUAL'),
        'urls_com_checks_ok': sum(1 for x in results if x.get('checks_status') == 'OK'),
        'urls_com_checks_revisar': sum(1 for x in results if x.get('checks_status') == 'REVISAR'),
        'urls_sem_checks': sum(1 for x in results if x.get('checks_status') == 'SEM_CHECKS'),
        'leis_recentes_ok': sum(1 for x in recentes_out if x.get('checks_status') == 'OK'),
        'leis_recentes_total': len(recentes_out),
        'resultados': results,
        'leis_recentes': recentes_out,
    }
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'\nResumo: {out["urls_ok"]}/{out["urls_unicas"]} URLs HTTP 200; acesso manual {out["urls_acesso_manual"]}; checks OK {out["urls_com_checks_ok"]}; revisar {out["urls_com_checks_revisar"]}; sem checks {out["urls_sem_checks"]}; leis recentes OK {out["leis_recentes_ok"]}/{out["leis_recentes_total"]}')
    print('Salvo em', os.path.relpath(OUT, os.path.join(BASE, '..', '..')))


if __name__ == '__main__':
    main()
