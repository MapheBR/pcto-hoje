# -*- coding: utf-8 -*-
"""Verifica normas federais no Planalto: status HTTP, titulo, ementa, alteracoes.
Uso: python legislacao_verificar_federal.py
Gera: pesquisa/dados/legislacao_federal_verificacao.json e HTML/TXT em pesquisa/fontes-primarias/legislacao/
"""
import os, re, json, hashlib, time, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legislacao_http import HEADERS
import requests
from bs4 import BeautifulSoup

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT_HTML = os.path.join(BASE, "fontes-primarias", "legislacao")
OUT_JSON = os.path.join(BASE, "dados", "legislacao_federal_verificacao.json")
os.makedirs(OUT_HTML, exist_ok=True)
os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)

P = "https://www.planalto.gov.br/ccivil_03"
NORMS = [
    # slug, rotulo, candidatos
    ("cf1988", "Constituição Federal de 1988", [P + "/constituicao/constituicao.htm"]),
    ("cp1940", "Código Penal (DL 2.848/1940)", [P + "/decreto-lei/del2848compilado.htm", P + "/decreto-lei/del2848.htm"]),
    ("cpp1941", "Código de Processo Penal (DL 3.689/1941)", [P + "/decreto-lei/del3689compilado.htm", P + "/decreto-lei/del3689.htm"]),
    ("l7716_1989", "Lei 7.716/1989 (racismo)", [P + "/leis/l7716.htm"]),
    ("l7960_1989", "Lei 7.960/1989 (prisão temporária)", [P + "/leis/l7960.htm"]),
    ("l8069_1990", "Lei 8.069/1990 (ECA)", [P + "/leis/l8069.htm"]),
    ("l8072_1990", "Lei 8.072/1990 (crimes hediondos)", [P + "/leis/l8072.htm"]),
    ("l8429_1992", "Lei 8.429/1992 (improbidade)", [P + "/leis/l8429.htm"]),
    ("l9099_1995", "Lei 9.099/1995 (JECRIM)", [P + "/leis/l9099.htm"]),
    ("l9455_1997", "Lei 9.455/1997 (tortura)", [P + "/leis/l9455.htm"]),
    ("l9503_1997", "Lei 9.503/1997 (CTB)", [P + "/leis/l9503compilado.htm", P + "/leis/l9503.htm"]),
    ("l9605_1998", "Lei 9.605/1998 (crimes ambientais)", [P + "/leis/l9605.htm"]),
    ("l9784_1999", "Lei 9.784/1999 (processo administrativo federal)", [P + "/leis/l9784.htm"]),
    ("l10826_2003", "Lei 10.826/2003 (Estatuto do Desarmamento)", [P + "/leis/2003/l10.826.htm", P + "/leis/2003/L10.826.htm"]),
    ("l11340_2006", "Lei 11.340/2006 (Maria da Penha)", [P + "/_ato2004-2006/2006/lei/l11340.htm"]),
    ("l11343_2006", "Lei 11.343/2006 (drogas)", [P + "/_ato2004-2006/2006/lei/l11343.htm"]),
    ("l12737_2012", "Lei 12.737/2012 (delitos informáticos)", [P + "/_ato2011-2014/2012/lei/l12737.htm"]),
    ("l12830_2013", "Lei 12.830/2013 (investigação criminal)", [P + "/_ato2011-2014/2013/lei/l12830.htm"]),
    ("l12850_2013", "Lei 12.850/2013 (organizações criminosas)", [P + "/_ato2011-2014/2013/lei/l12850.htm"]),
    ("l12852_2013", "Lei 12.852/2013 (Estatuto da Juventude)", [P + "/_ato2011-2014/2013/lei/l12852.htm"]),
    ("l12965_2014", "Lei 12.965/2014 (Marco Civil da Internet)", [P + "/_ato2011-2014/2014/lei/l12965.htm"]),
    ("l13709_2018", "Lei 13.709/2018 (LGPD)", [P + "/_ato2015-2018/2018/lei/l13709.htm"]),
    ("l13869_2019", "Lei 13.869/2019 (abuso de autoridade)", [P + "/_ato2019-2022/2019/lei/l13869.htm"]),
    ("l14133_2021", "Lei 14.133/2021 (licitações e contratos)", [P + "/_ato2019-2022/2021/lei/l14133.htm"]),
    ("l14344_2022", "Lei 14.344/2022 (violência doméstica contra criança/adolescente)", [P + "/_ato2019-2022/2022/lei/l14344.htm"]),
    ("l14735_2023", "Lei 14.735/2023 (LONPC)", [P + "/_ato2023-2026/2023/lei/l14735.htm"]),
    ("d8771_2016", "Decreto 8.771/2016 (Marco Civil - regulamento)", [P + "/_ato2015-2018/2016/decreto/d8771.htm"]),
    ("d11491_2023", "Decreto 11.491/2023 (Convenção de Budapeste)", [P + "/_ato2023-2026/2023/decreto/d11491.htm"]),
    ("d7037_2009", "Decreto 7.037/2009 (PNDH-3)", [P + "/_ato2007-2010/2009/decreto/d7037.htm"]),
]

def decode_bytes(content, headers):
    ctype = headers.get("Content-Type", "")
    m = re.search(r"charset=([\w-]+)", ctype, re.I)
    encs = []
    if m:
        encs.append(m.group(1))
    head = content[:3000].decode("ascii", "ignore")
    m2 = re.search(r'charset=["\']?([\w-]+)', head, re.I)
    if m2:
        encs.append(m2.group(1))
    encs += ["utf-8", "cp1252", "latin-1"]
    for e in encs:
        try:
            return content.decode(e), e
        except Exception:
            continue
    return content.decode("latin-1", "replace"), "latin-1"

def fetch_bytes(url):
    r = requests.get(url, headers=HEADERS, timeout=45, verify=True)
    return r

def norm_text(html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    txt = soup.get_text("\n")
    txt = re.sub(r"[ \t\xa0]+", " ", txt)
    txt = re.sub(r"\n\s*\n+", "\n", txt)
    return txt.strip()

def main():
    results = []
    for slug, rotulo, cands in NORMS:
        rec = {"slug": slug, "rotulo": rotulo, "candidatos": cands, "url_usada": None,
               "status": None, "titulo": None, "header_norm": None, "ementa": None,
               "bytes": None, "sha256": None, "encoding": None,
               "marcadores": {}, "trecho_inicial": None, "erro": None,
               "consultado_em": "28/12/2026"}
        ok = False
        for url in cands:
            try:
                r = fetch_bytes(url)
                rec["status"] = r.status_code
                rec["url_usada"] = url
                if r.status_code != 200 or len(r.content) < 1500:
                    rec["erro"] = f"HTTP {r.status_code}, {len(r.content)} bytes em {url}"
                    continue
                html, enc = decode_bytes(r.content, r.headers)
                txt = norm_text(html)
                # valida se e uma norma (contem "LEI", "DECRETO" ou "CONSTITUICAO")
                head = txt[:4000]
                rec["encoding"] = enc
                rec["bytes"] = len(r.content)
                rec["sha256"] = hashlib.sha256(r.content).hexdigest()
                rec["titulo"] = BeautifulSoup(html, "html.parser").title.get_text(strip=True) if BeautifulSoup(html, "html.parser").title else ""
                rec["trecho_inicial"] = "\n".join([l.strip() for l in head.split("\n") if l.strip()][:14])
                # header da norma
                mh = re.search(r"((?:LEI|DECRETO|DECRETO-LEI|EMENDA|CONSTITUIÇÃO)[^\n]{0,160}?(?:N[º°o]\s*[\d\.]+)[^\n]{0,200}?(?:DE\s+\d{1,2}\s+DE\s+[A-ZÇÃÉÊÍÓÔÚÂ]+(?:\s+DE)?\s+\d{4})?)", txt[:6000], re.I)
                rec["header_norm"] = mh.group(1).strip() if mh else None
                # ementa: texto entre a data e "O PRESIDENTE"/"Faço saber"/"O CONGRESSO"
                m_em = re.search(r"DE\s+\d{4}\s*\n?(.{0,700}?)\n\s*(?:O\s+PRESIDENTE|A\s+PRESIDENTA|O\s+GOVERNADOR|Faço saber|O CONGRESSO NACIONAL|Mensagem de veto)", txt[:8000], re.I | re.S)
                if m_em:
                    em = re.sub(r"\s+", " ", m_em.group(1)).strip()
                    rec["ementa"] = em[:500]
                # marcadores de alteracao
                marks = {}
                for label, pat in [
                    ("alterada_pela", r"Alterad[ao] pel[ao]"),
                    ("redacao_dada_pela", r"Redação dada pel[ao]"),
                    ("incluido_pela", r"Inclu[íi]d[ao] pel[ao]"),
                    ("revogado_pela", r"Revogad[ao] pel[ao]"),
                    ("vide", r"\bVide\b"),
                    ("vigencia", r"Vigência"),
                    ("mensagem_veto", r"Mensagem de veto"),
                    ("promulgacao_partes_vetadas", r"Promulgação partes vetadas"),
                ]:
                    marks[label] = len(re.findall(pat, txt, re.I))
                rec["marcadores"] = marks
                # salvar html e txt
                hp = os.path.join(OUT_HTML, slug + ".html")
                with open(hp, "w", encoding="utf-8") as f:
                    f.write(html)
                tp = os.path.join(OUT_HTML, slug + ".txt")
                with open(tp, "w", encoding="utf-8") as f:
                    f.write(txt)
                rec["arquivo_html"] = os.path.relpath(hp, BASE).replace("\\", "/")
                rec["arquivo_txt"] = os.path.relpath(tp, BASE).replace("\\", "/")
                ok = True
                break
            except Exception as e:
                rec["erro"] = f"{type(e).__name__}: {str(e)[:200]}"
                continue
        rec["ok"] = ok
        results.append(rec)
        print(f"[{'OK' if ok else 'FALHA'}] {slug}: {rec['header_norm']} | status={rec['status']} | {rec['url_usada']}")
        time.sleep(0.4)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print("SALVO:", OUT_JSON)

if __name__ == "__main__":
    main()
