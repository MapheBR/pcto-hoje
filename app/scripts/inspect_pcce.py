# -*- coding: utf-8 -*-
import re
import pymupdf

full = '\n'.join(p.get_text() for p in pymupdf.open('pesquisa/fontes-primarias/provas/banca_pcce25_delegado_prova_obj.pdf'))
ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,3})\s*$', full))
print('questões:', len(ms))
for i, m in enumerate(ms):
    num = int(m.group(1))
    start = m.end()
    end = ms[i + 1].start() if i + 1 < len(ms) else len(full)
    body = re.sub(r'\s+', ' ', full[start:end]).strip()
    print(f'{num:03d} | {body[:165]}')
# linhas de seção que contenham palavras-chave
print('\n--- POSSIVEIS SECOES ---')
for l in full.splitlines():
    s = l.strip()
    if 3 < len(s) < 55 and re.search(r'LÍNGUA|PORTUGU|INFORM|RACIOC|LÓGIC|CONTAB|ESTAT|ADMIN|CONSTIT|PENAL|PROCESSUAL|LEGIS|HUMAN|DIREITO|CRIMIN|MEDIC|CIÊNCIAS|CONTABEIS|ECONOM|TRIBUT|CIVIL|TRABALH|EMPRES|INTERNAC|FILOSOF|SOCIOLOG|PSICOLOG|ATUALIDAD|BÁSIC|GERAIS|ESPECÍFIC|CONHECIMENT', s, re.I):
        if not s.endswith('.') and len(s) < 50:
            print(' ', repr(s))
