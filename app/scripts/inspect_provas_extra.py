# -*- coding: utf-8 -*-
import re
import pymupdf

for f in ['banca_pcce25_delegado_prova_obj.pdf', 'banca_cbmto22_prova_obj_c1.pdf']:
    doc = pymupdf.open('pesquisa/fontes-primarias/provas/' + f)
    print('=' * 30, f, 'pgs', len(doc), '=' * 30)
    for i, p in enumerate(doc[:2]):
        print('p', i + 1, '|', re.sub(r'\s+', ' ', p.get_text())[:500])
    full = '\n'.join(p.get_text() for p in doc)
    print('--- headings/keywords ---')
    seen = []
    for l in full.splitlines():
        s = l.strip()
        if 3 < len(s) < 80 and re.search(r'PORTUGU|INFORM|RACIOC|LÓGIC|LOGIC|CONTAB|ESTAT|ADMIN|CONSTIT|PENAL|DIREITO|LEGIS|HUMAN|HIST|GEOG|MATEM|ATUAL|REGION|CONHECIMENT|TÉCNIC|ESPECÍF|BÁSIC|GERAIS|LÍNGUA', s, re.I):
            if s not in seen:
                seen.append(s)
                print(' ', repr(s))
    # count question markers
    qs = re.findall(r'(?im)^\s*(?:QUEST[ÃA]O\s+)?(\d{1,3})\s*$', full)
    print('marcadores numéricos (amostra):', qs[:10], '... total', len(qs))
    q2 = re.findall(r'(?i)Quest[ãa]o\s+(\d{1,3})', full)
    print('ocorrências "Questão N":', len(q2), q2[:8], q2[-5:] if q2 else [])
    print()
