import re

p = r'pesquisa/fontes-primarias/edital-oficial-investigador.txt'
t = open(p, encoding='utf-8').read()
print('TOTAL CHARS:', len(t))

# Show first 3 pages content (non-empty)
pages = re.split(r'===== PAGINA (\d+) =====', t)
# pages: ['', '1', text, '2', text...]
for i in range(1, min(len(pages), 9), 2):
    num = pages[i]
    body = pages[i+1].strip()
    print(f'\n######## PAGINA {num} ########')
    print(body[:2200])

terms = [
    'OFICIAL INVESTIGADOR', 'NÍVEL SUPERIOR', 'REMUNERAÇÃO', 'TAXA', 'INSCRI',
    'DATA DA PROVA', 'PROVA OBJETIVA', 'PROVA DISCURSIVA', 'DISCIPLINAS',
    'PESO', 'NÚMERO DE QUESTÕES', 'AVALIAÇÃO PSICOLÓGICA', 'INVESTIGAÇÃO SOCIAL',
    'TESTE DE APTIDÃO FÍSICA', 'CRONOGRAMA', 'CRITÉRIOS DE AVALIAÇÃO', 'RETIFICA'
]
for term in terms:
    idxs = [m.start() for m in re.finditer(term, t, flags=re.IGNORECASE)]
    print(f'TERM {term!r}: {len(idxs)} matches; first at {idxs[:5]}')
