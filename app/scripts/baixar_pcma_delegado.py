# -*- coding: utf-8 -*-
import re
import requests
import pymupdf

base = 'https://cdn.cebraspe.org.br/concursos/pc_ma_26_delegado/arquivos/'
files = {
    'prova': '656D00BAE831C932D2309E85E6891E3D78938C176E115A3AFEEF23B66F3D607E.pdf',
    'gab': 'BEC521E94B711EE3ACE839AA60BE52A99AE00C5BAF32FD73CCF3E3499BD291A1.pdf',
}
s = requests.Session(); s.headers.update({'User-Agent': 'Mozilla/5.0'})
for key, name in files.items():
    r = s.get(base + name, timeout=90)
    print(key, r.status_code, len(r.content), r.headers.get('content-type'))
    if r.status_code == 200 and r.content[:4] == b'%PDF':
        out = f'pesquisa/fontes-primarias/provas/banca_pcmadeleg26_{key}.pdf'
        open(out, 'wb').write(r.content)
        txt = '\n'.join(p.get_text() for p in pymupdf.open(out))
        print('pages/chars', len(pymupdf.open(out)), len(txt))
        if key == 'prova':
            # listar comandos e seções prováveis
            ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,3})\s*$', txt))
            print('questões', len(ms))
            for m in ms[:100]:
                num = int(m.group(1))
                seg = re.sub(r'\s+', ' ', txt[m.end():m.end()+180])
                print(f'{num:03d} | {seg[:150]}')
        else:
            print('GAB:', re.sub(r'\s+', ' ', txt)[:300])
