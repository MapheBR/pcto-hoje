# -*- coding: utf-8 -*-
import re
import requests
import pymupdf

# Baixar gabarito definitivo do CBM-TO 2022 cargo 1
url_gab = 'https://cdn.cebraspe.org.br/concursos/cbm_to_22/arquivos/GAB_DEFINITIVO_795_CBM_TO_001_01.PDF'
out_gab = 'pesquisa/fontes-primarias/provas/banca_cbmto22_gab_def_c1.pdf'
r = requests.get(url_gab, timeout=60, headers={'User-Agent': 'Mozilla/5.0'})
print('gab download:', r.status_code, len(r.content), r.headers.get('content-type'))
if r.status_code == 200 and r.content[:4] == b'%PDF':
    open(out_gab, 'wb').write(r.content)
    doc = pymupdf.open(out_gab)
    txt = '\n'.join(p.get_text() for p in doc)
    print('GAB TEXT:', re.sub(r'\s+', ' ', txt)[:700])

doc = pymupdf.open('pesquisa/fontes-primarias/provas/banca_cbmto22_prova_obj_c1.pdf')
full = '\n'.join(p.get_text() for p in doc)
ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,2})\s*$', full))
print('questões encontradas:', len(ms))
for i, m in enumerate(ms):
    start = m.end()
    end = ms[i + 1].start() if i + 1 < len(ms) else len(full)
    body = re.sub(r'\s+', ' ', full[start:end]).strip()
    print(f"{int(m.group(1)):02d} | {body[:170]}")
# linhas de seção prováveis (caixa alta/mista curta)
print('\n--- POSSÍVEIS TÍTULOS ---')
for l in full.splitlines():
    s = l.strip()
    if 3 < len(s) < 55 and re.search(r'Língua Portuguesa|Matemática|Tocantins|Estatuto|Atividades Técnicas|Conhecimentos|Informática|Raciocínio|Atualidades|Legislação|Direito|Português|História|Geografia', s, re.I) and '?' not in s and not s.endswith('.'):
        print(' ', repr(s))
