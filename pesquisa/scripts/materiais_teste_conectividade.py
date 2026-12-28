# -*- coding: utf-8 -*-
"""Teste rápido de conectividade com sites oficiais candidatos (28/12/2026)."""
import sys, io, time
import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/126.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}

URLS = [
    "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm",
    "https://www.cebraspe.org.br/",
    "https://www.gov.br/planalto/pt-br",
    "https://www.to.gov.br/",
    "https://www.al.to.gov.br/",
    "https://diariooficial.to.gov.br/",
    "https://site.cfp.org.br/",
    "https://www.bcb.gov.br/",
    "https://www.gov.br/anpd/pt-br",
    "https://www.cgi.br/",
    "https://www.cert.br/",
    "https://www.ibge.gov.br/",
]

for u in URLS:
    t0 = time.time()
    try:
        r = requests.get(u, headers=HEADERS, timeout=30, allow_redirects=True)
        ct = r.headers.get("content-type", "")
        print(f"{r.status_code} | {len(r.content):>9} B | {time.time()-t0:5.1f}s | {ct[:40]:40} | {u} -> {r.url[:90]}")
    except Exception as e:
        print(f"ERRO | {type(e).__name__}: {str(e)[:110]} | {u}")
