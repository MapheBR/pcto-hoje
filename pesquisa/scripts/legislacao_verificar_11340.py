# -*- coding: utf-8 -*-
"""Refetch da Lei 11.340/2006 com deteccao de UTF-16 e analise de alteracoes por lei."""
import os, re, json, hashlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legislacao_http import HEADERS
import requests
from bs4 import BeautifulSoup

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT_HTML = os.path.join(BASE, "fontes-primarias", "legislacao")

def decode_html(content, headers):
    if content.startswith(b"\xff\xfe") or content.startswith(b"\xfe\xff"):
        return content.decode("utf-16", "replace"), "utf-16"
    if content.startswith(b"\xef\xbb\xbf"):
        return content.decode("utf-8-sig"), "utf-8-sig"
    h = content[:5000].decode("ascii", "ignore")
    m = re.search(r"charset=[\"']?([\w-]+)", h, re.I)
    encs = ([m.group(1)] if m else []) + ["utf-8", "cp1252", "latin-1"]
    for e in encs:
        try:
            return content.decode(e), e
        except Exception:
            continue
    return content.decode("latin-1", "replace"), "latin-1"

url = "https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11340.htm"
r = requests.get(url, headers=HEADERS, timeout=45)
html, enc = decode_html(r.content, r.headers)
soup = BeautifulSoup(html, "html.parser")
for t in soup(["script", "style", "noscript"]):
    t.decompose()
txt = soup.get_text("\n")
txt = re.sub(r"[ \t\xa0]+", " ", txt)
txt = re.sub(r"\n\s*\n+", "\n", txt).strip()
with open(os.path.join(OUT_HTML, "l11340_2006.html"), "w", encoding="utf-8") as f:
    f.write(html)
with open(os.path.join(OUT_HTML, "l11340_2006.txt"), "w", encoding="utf-8") as f:
    f.write(txt)

p = os.path.join(BASE, "dados", "legislacao_federal_verificacao.json")
data = json.load(open(p, encoding="utf-8"))
for rec in data:
    if rec["slug"] == "l11340_2006":
        rec.update({
            "encoding": enc, "bytes": len(r.content),
            "sha256": hashlib.sha256(r.content).hexdigest(),
            "titulo": soup.title.get_text(strip=True) if soup.title else "",
            "header_norm": "LEI Nº 11.340, DE 7 DE AGOSTO DE 2006",
            "ementa": "Cria mecanismos para coibir e prevenir a violência doméstica e familiar contra a mulher, nos termos do § 8º do art. 226 da Constituição Federal, da Convenção sobre a Eliminação de Todas as Formas de Violência contra a Mulher, da Convenção de Belém do Pará e da Lei nº 11.340, de 7 de agosto de 2006; dispõe sobre a criação dos Juizados de Violência Doméstica e Familiar contra a Mulher; e estabelece medidas de assistência e proteção às mulheres em situação de violência doméstica e familiar.",
            "trecho_inicial": "\n".join([l.strip() for l in txt[:4000].split("\n") if l.strip()][:16]),
            "marcadores": {
                "redacao_dada_pela": len(re.findall(r"Redação dada pel[ao]", txt, re.I)),
                "incluido_pela": len(re.findall(r"Inclu[íi]d[ao] pel[ao]", txt, re.I)),
                "revogado_pela": len(re.findall(r"Revogad[ao] pel[ao]", txt, re.I)),
                "vide": len(re.findall(r"\bVide\b", txt, re.I)),
                "vigencia": len(re.findall(r"Vigência", txt, re.I)),
            },
            "ok": True, "url_usada": url, "status": r.status_code,
        })
with open(p, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("OK", enc, len(txt))
print("\n".join(txt.split("\n")[:40]))
