# -*- coding: utf-8 -*-
import re

t = open('pesquisa/fontes-primarias/doe-to-5854.txt', encoding='utf-8').read()
parts = t.split('===== PAGINA ')
pages = {}
for p in parts[1:]:
    num, _, body = p.partition('=====')
    pages[int(num)] = body

for termo in ['EDITAL Nº 1 - PCTO - OFICIAL INVESTIGADOR', 'ANEXO I', 'ANEXO IV', 'PERITO OFICIAL', 'DELEGADO DE POLÍCIA CIVIL']:
    hits = [(n, len(re.findall(re.escape(termo), b))) for n, b in pages.items() if termo in b]
    print(termo, '->', hits[:40])

# trecho final do edital oficial (procurar 'ANEXO IV' e 'ANEXO V' etc)
for n in range(65, 78):
    b = pages[n]
    print(f'--- p{n} ---', re.sub(r'\s+', ' ', b[:260]))
