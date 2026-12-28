# -*- coding: utf-8 -*-
"""Helper de acesso HTTP para verificacao de normas (prefixo legislacao_)."""
import sys, re, json, time, hashlib, os
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}

def fetch(url, timeout=40, encoding=None):
    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout, verify=True)
        if encoding:
            r.encoding = encoding
        return r
    except requests.exceptions.SSLError as e:
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout, verify=False)
            r._ssl_insecure = True
            return r
        except Exception as e2:
            raise e2
    except Exception as e:
        raise e

def text_of(html, encoding="utf-8"):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    txt = soup.get_text("\n")
    txt = re.sub(r"\n\s*\n+", "\n", txt)
    txt = re.sub(r"[ \t]+", " ", txt)
    return txt.strip()

def title_of(html):
    soup = BeautifulSoup(html, "html.parser")
    if soup.title:
        return soup.title.get_text(" ", strip=True)
    return ""

def first_lines(txt, n=12):
    lines = [l.strip() for l in txt.split("\n") if l.strip()]
    return "\n".join(lines[:n])

if __name__ == "__main__":
    url = sys.argv[1]
    r = fetch(url)
    print("STATUS", r.status_code, "BYTES", len(r.content), "ENC", r.encoding)
    print("TITLE", title_of(r.text))
    print("FINAL_URL", r.url)
    print(first_lines(text_of(r.text), 30))
