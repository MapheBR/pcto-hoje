import json
import os
import re
from pypdf import PdfReader

src = 'pesquisa/fontes-primarias/edital-oficial-investigador-cebraspe.pdf'
outdir = 'pesquisa/fontes-primarias/edital-oficial-paginas'
os.makedirs(outdir, exist_ok=True)
r = PdfReader(src)
full = []
for i, p in enumerate(r.pages, start=1):
    t = (p.extract_text() or '').strip()
    open(f'{outdir}/p{i:02d}.txt', 'w', encoding='utf-8').write(t)
    full.append(f'\n\n===== PAGINA {i} =====\n{t}')
txt = ''.join(full)
open('pesquisa/fontes-primarias/edital-oficial-investigador-oficial.txt', 'w', encoding='utf-8').write(txt)
print('pages', len(r.pages), 'chars', len(txt), 'replacement', txt.count('\ufffd'))

# print clean sections to a digest file for reading
def page(n):
    return open(f'{outdir}/p{n:02d}.txt', encoding='utf-8').read()

with open('pesquisa/fontes-primarias/digesto-edital.txt', 'w', encoding='utf-8') as f:
    for label, rng in [
        ('DISPOSICOES/CARGO/VAGAS', range(2, 5)),
        ('INSCRICOES', range(14, 17)),
        ('ETAPAS/PROVA OBJETIVA/DISCURSIVA', range(24, 30)),
    ]:
        f.write(f'\n\n================ {label} ================\n')
        for n in rng:
            f.write(f'\n--- p{n} ---\n{page(n)}\n')
print('digest written')
