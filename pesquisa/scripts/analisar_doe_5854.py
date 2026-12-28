# -*- coding: utf-8 -*-
import re

t = open('pesquisa/fontes-primarias/doe-to-5854.txt', encoding='utf-8').read()
parts = t.split('===== PAGINA ')
pages = {}
for p in parts[1:]:
    num, _, body = p.partition('=====')
    pages[int(num)] = body

# localizar início do edital do Oficial Investigador e limites
starts = []
for n, body in pages.items():
    if 'EDITAL Nº 1 - PCTO - OFICIAL INVESTIGADOR' in body or 'CONCURSO PÚBLICO PARA O PROVIMENTO DE VAGAS NO' in body and 'OFICIAL INVESTIGADOR' in body:
        starts.append(n)
print('Páginas com cabeçalho/Edital Oficial Investigador:', starts)
# intervalo
ini = min(starts)
# achar última página que contém ANEXO ou conteúdo do edital oficial
for n in range(ini-2, min(ini+45, max(pages)+1)):
    b = pages.get(n, '')
    head = re.sub(r'\s+', ' ', b[:180])
    print(f'p{n}: {head[:150]}')
# contexto do contrato 2555/2026 no DOE 5858
t8 = open('pesquisa/fontes-primarias/doe/doe-to-5858.txt', encoding='utf-8').read()
i = t8.find('Contrato nº 2555/2026')
if i >= 0:
    page = t8[:i].count('===== PAGINA')
    print('\nContrato 2555/2026 na página PDF', page + 1)
    print(re.sub(r'[ \t]+', ' ', t8[i-500:i+1300]))
