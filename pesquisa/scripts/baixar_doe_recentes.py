# -*- coding: utf-8 -*-
"""Baixa edições do DOE-TO posteriores à 5854 e procura por menções ao concurso PCTO / retificações."""
import os
import re
import warnings

import requests

warnings.filterwarnings('ignore')
OUT_DIR = 'pesquisa/fontes-primarias/doe'
os.makedirs(OUT_DIR, exist_ok=True)

s = requests.Session()
s.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36',
    'Accept': 'application/pdf,*/*',
})

termos = ['PCTO', 'PC_TO', 'Cebraspe', 'Oficial Investigador', 'Polícia Civil', 'retificação', 'RETIFICAÇÃO']
for ed in range(5855, 5866):
    url = f'https://doe.to.gov.br/diario/{ed}/download'
    try:
        r = s.get(url, timeout=90, verify=False)
        ct = (r.headers.get('content-type') or '').lower()
        print(f'edição {ed}: HTTP {r.status_code} ct={ct[:40]} len={len(r.content)}')
        if r.status_code == 200 and 'pdf' in ct and r.content[:4] == b'%PDF':
            pdf = os.path.join(OUT_DIR, f'doe-to-{ed}.pdf')
            with open(pdf, 'wb') as f:
                f.write(r.content)
            try:
                import pymupdf
                doc = pymupdf.open(pdf)
                txt = []
                for i, page in enumerate(doc):
                    txt.append(f'\n===== PAGINA {i+1} =====\n' + page.get_text())
                full = ''.join(txt)
                txt_path = os.path.join(OUT_DIR, f'doe-to-{ed}.txt')
                with open(txt_path, 'w', encoding='utf-8') as f:
                    f.write(full)
                hits = {t: full.count(t) for t in termos if full.count(t)}
                print(f'   páginas={doc.page_count} chars={len(full)} hits={hits}')
                # mostra trechos de retificação/concurso
                for t in ['Oficial Investigador', 'PCTO', 'PC_TO']:
                    for m in list(re.finditer(re.escape(t), full))[:4]:
                        seg = full[max(0, m.start()-200):m.start()+300].replace('\n', ' ')
                        print(f'   [{t}] ...{seg}...')
            except Exception as e:
                print('   ERRO texto:', repr(e)[:200])
        elif r.status_code == 200:
            print('   não-PDF:', r.content[:120])
    except Exception as e:
        print(f'edição {ed}: ERRO', repr(e)[:180])
