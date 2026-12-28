# -*- coding: utf-8 -*-
"""Baixa arquivos (PDF/HTML) listados em um manifesto JSON para pesquisa/fontes-primarias/provas/
e registra metadados em pesquisa/dados/questoes_downloads.csv.

Manifesto: lista de objetos {"arquivo": nome_local, "url": url, "prova_id": id, "tipo": prova|gabarito|edital|outro}
Uso: python questoes_baixar.py <manifesto.json>
"""
import csv
import hashlib
import json
import os
import sys
import time

import requests

try:
    import pymupdf
except Exception:
    import fitz as pymupdf

OUT = 'pesquisa/fontes-primarias/provas'
CSV = 'pesquisa/dados/questoes_downloads.csv'
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.dirname(CSV), exist_ok=True)

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'})


def pdf_pages(path):
    try:
        d = pymupdf.open(path)
        n = d.page_count
        d.close()
        return n
    except Exception as e:
        return f'ERR:{e!r}'[:60]


def main(manifest):
    items = json.load(open(manifest, encoding='utf-8'))
    rows = []
    for it in items:
        dst = os.path.join(OUT, it['arquivo'])
        rec = {'prova_id': it.get('prova_id', ''), 'tipo': it.get('tipo', ''), 'arquivo': it['arquivo'], 'url': it['url']}
        if os.path.exists(dst) and os.path.getsize(dst) > 1000:
            b = open(dst, 'rb').read(8)
            rec.update(status='ja_existente', bytes=os.path.getsize(dst), assinatura=b[:5].decode('latin1'),
                       paginas=pdf_pages(dst) if b[:4] == b'%PDF' else '', sha256=hashlib.sha256(open(dst, 'rb').read()).hexdigest()[:16])
            rows.append(rec)
            print(f"[JA] {it['arquivo']} {rec['bytes']}b pag={rec['paginas']}")
            continue
        ok = False
        last = ''
        for attempt in range(3):
            try:
                with s.get(it['url'], timeout=120, stream=True) as r:
                    if r.status_code != 200:
                        last = f'HTTP {r.status_code}'
                        break
                    with open(dst, 'wb') as f:
                        for chunk in r.iter_content(65536):
                            if chunk:
                                f.write(chunk)
                ok = True
                break
            except Exception as e:
                last = repr(e)[:120]
                time.sleep(2)
        if ok:
            b = open(dst, 'rb').read()
            sig = b[:5].decode('latin1')
            ispdf = b[:4] == b'%PDF'
            rec.update(status='baixado', bytes=len(b), assinatura=sig,
                       paginas=pdf_pages(dst) if ispdf else '', sha256=hashlib.sha256(b).hexdigest()[:16])
            print(f"[OK] {it['arquivo']} {len(b)}b sig={sig!r} pag={rec['paginas']}")
        else:
            rec.update(status='falha', bytes='', assinatura='', paginas='', sha256='', erro=last)
            print(f"[ERRO] {it['arquivo']} {last}")
        rows.append(rec)

    # grava CSV cumulativo (substitui registros do mesmo arquivo)
    old = []
    if os.path.exists(CSV):
        old = list(csv.DictReader(open(CSV, encoding='utf-8')))
    idx = {r['arquivo']: r for r in old}
    for r in rows:
        idx[r['arquivo']] = r
    cols = ['prova_id', 'tipo', 'arquivo', 'url', 'status', 'bytes', 'assinatura', 'paginas', 'sha256', 'erro']
    with open(CSV, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in idx.values():
            w.writerow({k: r.get(k, '') for k in cols})
    print('CSV atualizado:', CSV, len(idx), 'linhas')


if __name__ == '__main__':
    main(sys.argv[1])
