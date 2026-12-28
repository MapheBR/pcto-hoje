# -*- coding: utf-8 -*-
"""Baixa a edição 5854 do Diário Oficial do Estado do Tocantins (doe.to.gov.br) e extrai texto."""
import os
import sys

import requests

URL = 'https://doe.to.gov.br/diario/5854/download'
OUT = 'pesquisa/fontes-primarias/doe-to-5854.pdf'

os.makedirs('pesquisa/fontes-primarias', exist_ok=True)
s = requests.Session()
s.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36',
    'Accept': 'application/pdf,*/*',
})
try:
    with s.get(URL, timeout=120, stream=True, verify=False) as r:
        print('status', r.status_code, 'content-type', r.headers.get('content-type'), 'len', r.headers.get('content-length'))
        if r.status_code == 200 and 'pdf' in (r.headers.get('content-type') or '').lower():
            with open(OUT, 'wb') as f:
                for chunk in r.iter_content(65536):
                    if chunk:
                        f.write(chunk)
            print('salvo', OUT, os.path.getsize(OUT), 'bytes')
        else:
            print('resposta inesperada; primeiros bytes:', r.raw.read(300)[:300])
except Exception as e:
    print('ERRO', repr(e)[:300])
    sys.exit(1)

if os.path.exists(OUT) and os.path.getsize(OUT) > 1000:
    try:
        import pymupdf
        doc = pymupdf.open(OUT)
        print('páginas', doc.page_count)
        texto = []
        for i, page in enumerate(doc):
            texto.append(f'\n===== PAGINA {i+1} =====\n' + page.get_text())
        with open('pesquisa/fontes-primarias/doe-to-5854.txt', 'w', encoding='utf-8') as f:
            f.write(''.join(texto))
        print('texto extraído:', sum(len(t) for t in texto), 'chars')
        # procura menções ao concurso
        full = ''.join(texto)
        for termo in ['Oficial Investigador', 'PC_TO_26', 'PCTO', 'Cebraspe', 'Edital nº 1']:
            idx = full.find(termo)
            print(f'  termo {termo!r}: primeira posição {idx}')
    except Exception as e:
        print('ERRO extração:', repr(e)[:300])
