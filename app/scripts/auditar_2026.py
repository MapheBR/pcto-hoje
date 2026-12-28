# -*- coding: utf-8 -*-
"""Baixa textos oficiais do Planalto e destaca alterações de 2025/2026.
Uso: python -X utf8 app/scripts/auditar_2026.py [nome]
Gera pesquisa/fontes-primarias/legislacao/atual_<nome>.txt
"""
import html
import os
import re
import sys
import time
import unicodedata

import requests

P = 'https://www.planalto.gov.br/ccivil_03/'
FONTES = {
    'cf': ('Constituição Federal', P + 'constituicao/constituicao.htm'),
    'cp': ('Código Penal', P + 'decreto-lei/del2848compilado.htm'),
    'cpp': ('Código de Processo Penal', P + 'decreto-lei/del3689compilado.htm'),
    'l8072': ('Lei 8.072/1990 — Hediondos', P + 'leis/l8072.htm'),
    'l9455': ('Lei 9.455/1997 — Tortura', P + 'leis/l9455.htm'),
    'l11340': ('Lei 11.340/2006 — Maria da Penha', P + '_ato2004-2006/2006/lei/l11340.htm'),
    'l11343': ('Lei 11.343/2006 — Drogas', P + '_ato2004-2006/2006/lei/l11343.htm'),
    'l10826': ('Lei 10.826/2003 — Desarmamento', P + 'leis/2003/l10.826.htm'),
    'l12850': ('Lei 12.850/2013 — Organizações Criminosas', P + '_ato2011-2014/2013/lei/l12850.htm'),
    'l9605': ('Lei 9.605/1998 — Crimes Ambientais', P + 'leis/l9605.htm'),
    'l8069': ('Lei 8.069/1990 — ECA', P + 'leis/l8069.htm'),
    'l15358': ('Lei 15.358/2026 — Marco do Crime Organizado', P + '_ato2023-2026/2026/lei/l15358.htm'),
}
BASE = os.path.join(os.path.dirname(__file__), '..', '..', 'pesquisa', 'fontes-primarias', 'legislacao')
S = requests.Session()
S.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'pt-BR,pt;q=0.9',
})


def fetch(url):
    for k in range(5):
        try:
            r = S.get(url, timeout=45)
            if r.status_code == 200:
                return r
        except Exception:
            pass
        time.sleep(2 + k)
    raise RuntimeError('falha ao baixar ' + url)


def get_text(key):
    label, url = FONTES[key]
    path = os.path.join(BASE, f'atual_{key}.txt')
    txt = None
    if os.path.exists(path) and os.path.getsize(path) > 500:
        txt = open(path, encoding='utf-8').read()
    else:
        r = fetch(url)
        raw = r.content.decode(r.apparent_encoding or 'utf-8', errors='ignore')
        raw = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', raw)
        raw = re.sub(r'(?is)<[^>]+>', ' ', raw)
        txt = re.sub(r'\s+', ' ', html.unescape(raw)).strip()
        open(path, 'w', encoding='utf-8').write(txt)
        time.sleep(1.5)
    return label, url, txt


def strip_acc(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def main():
    keys = sys.argv[1:] or ['cf', 'l9455', 'l11343', 'l11340', 'l12850', 'l15358']
    for k in keys:
        if k not in FONTES:
            print('Chave inválida:', k, '| opções:', ', '.join(FONTES)); continue
        label, url, txt = get_text(k)
        print('=' * 20, label, '|', len(txt), 'chars')
        # frases/trechos que mencionam 2025/2026 ou 'Lei nº 15.'
        seen = set()
        for m in re.finditer(r'(?:Lei|Emenda Constitucional)\s+n[º°o]?\s*15\.\d{3}[^.;]{0,80}(?:2025|2026)', txt, re.I):
            a = max(0, m.start() - 260)
            b = min(len(txt), m.end() + 420)
            frag = txt[a:b]
            sig = re.sub(r'\W+', '', frag)[:120]
            if sig in seen:
                continue
            seen.add(sig)
            print('  ...', frag)
            if len(seen) >= 12:
                break
        if not seen:
            print('  (sem menção a Lei/EC 15.xxx 2025/2026)')


if __name__ == '__main__':
    main()
