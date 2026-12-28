# -*- coding: utf-8 -*-
import re
import pymupdf

for f in ['banca_pcma26_investigador_prova_obj_g1.pdf', 'banca_pcma26_investigador_prova_obj_g2.pdf']:
    doc = pymupdf.open('pesquisa/fontes-primarias/provas/' + f)
    full = '\n'.join(p.get_text() for p in doc)
    print('=' * 90)
    print(f)
    # cabeçalhos de disciplina em maiúsculas
    heads = [l.strip() for l in full.splitlines() if l.strip() and l.strip() == l.strip().upper() and len(l.strip()) > 4 and not re.search(r'\d', l.strip())]
    seen = []
    for h in heads:
        if h not in seen:
            seen.append(h)
    print('CABECALHOS:', seen[:80])
    qs = re.findall(r'(?im)^\s*(?:QUEST[ÃA]O\s*)?(\d{1,3})\s*$', full)
    print('nums soltos:', qs[:20], '...', len(qs))
    # procurar linhas 'QUESTÃO N'
    print('ocorrências QUESTÃO:', len(re.findall(r'(?i)QUEST[ÃA]O\s*\d+', full)))
    print('--- primeiros 1800 chars ---')
    print(full[:1800])
