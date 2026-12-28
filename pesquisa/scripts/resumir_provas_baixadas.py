# -*- coding: utf-8 -*-
import glob
import os
import re

import pymupdf

files = sorted(glob.glob('pesquisa/fontes-primarias/provas/banca_*.pdf'))
for f in files:
    try:
        doc = pymupdf.open(f)
        first = doc[0].get_text()
        full = ''.join(p.get_text() for p in doc)
        lines = [re.sub(r'\s+', ' ', l).strip() for l in first.splitlines() if l.strip()]
        print('=' * 100)
        print(os.path.basename(f), '| pages', doc.page_count, '| chars', len(full))
        print('  HEAD:', ' / '.join(lines[:14])[:650])
        # contar questões aproximadas por padrão "questão" ou "Q" no texto
        qs = len(re.findall(r'(?im)^\s*(?:QUEST[ÃA]O|Q)\s*\d{1,3}\b', full))
        print('  QUESTOES_DETECTADAS:', qs)
        # opções A-E?
        print('  tem A-E?', bool(re.search(r'(?m)^\s*A\s', full) and re.search(r'(?m)^\s*E\s', full)), '| Certo/Errado?', 'Certo' in full[:5000] or 'ERRADO' in full[:5000])
    except Exception as e:
        print(os.path.basename(f), 'ERRO', e)
