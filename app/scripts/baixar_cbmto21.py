# -*- coding: utf-8 -*-
import re
import requests
import pymupdf

base = 'https://cdn.cebraspe.org.br/concursos/cbm_to_21/arquivos/'
files = {
    'prova': 'MATRIZ_581_CBMTO_001_00.PDF',
    'gab': 'GAB_DEFINITIVO_MATRIZ_581_CBMTO_001_00.PDF',
}
s = requests.Session(); s.headers.update({'User-Agent': 'Mozilla/5.0'})
for key, name in files.items():
    url = base + name
    r = s.get(url, timeout=90)
    print(key, r.status_code, len(r.content), r.headers.get('content-type'))
    if r.status_code == 200 and r.content[:4] == b'%PDF':
        out = f'pesquisa/fontes-primarias/provas/banca_cbmto21_{key}_c1.pdf'
        open(out, 'wb').write(r.content)
        doc = pymupdf.open(out)
        txt = '\n'.join(p.get_text() for p in doc)
        print('pages', doc.page_count, 'chars', len(txt))
        if key == 'prova':
            ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,2})\s*$', txt))
            print('questões', len(ms))
            # imprimir cabeçalhos prováveis e comandos resumidos
            for l in txt.splitlines():
                st = l.strip()
                if 3 < len(st) < 55 and re.search(r'Língua|Portugu|Matemát|Tocantins|Informát|Racioc|Direito|Legisla|Atual|Estat|Contab|Conhecimento', st, re.I) and not st.endswith('.') and '?' not in st:
                    print('  SEC?', repr(st))
            for i, m in enumerate(ms):
                num = int(m.group(1)); start = m.end(); end = ms[i+1].start() if i+1 < len(ms) else len(txt)
                body = re.sub(r'\s+', ' ', txt[start:end]).strip()
                if num <= 3 or num >= len(ms) - 12:
                    print(f'  Q{num:02d} | {body[:150]}')
        else:
            print('GAB:', re.sub(r'\s+', ' ', txt)[:500])
