import re

t = open('pesquisa/fontes-primarias/edital-oficial-investigador.txt', encoding='utf-8').read()
pages = re.split(r'===== PAGINA (\d+) =====', t)

# Print section headings
for i in range(1, len(pages), 2):
    num = pages[i]
    body = pages[i + 1]
    for line in body.splitlines():
        s = line.strip()
        if re.match(r'^\d{1,2}(\.\d+)?\s+[A-Z�\u00c0-\u00de]{3,}', s) and len(s) < 120:
            print(f'p{num}: {s}')
