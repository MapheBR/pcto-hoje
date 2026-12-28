# -*- coding: utf-8 -*-
"""Consulta a API pública do Cebraspe (evento pc_to_26_oficial) e o portal para verificar
edital de abertura, retificações e comunicados. Registra data/hora de consulta.
Uso: $env:PYTHONIOENCODING='utf-8'; python pesquisa/scripts/edital_checar_retificacoes.py
"""
import json
import sys
from datetime import datetime, timezone, timedelta

import requests

API = "https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial"
PORTAL = "https://www.cebraspe.org.br/concursos/pc_to_26_oficial"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
H = {"User-Agent": UA, "Accept": "application/json,text/plain,*/*", "Accept-Language": "pt-BR,pt;q=0.9"}

agora = datetime.now(timezone(timedelta(hours=-3)))
print(f"CONSULTA (horário de Brasília): {agora.strftime('%d/%m/%Y %H:%M:%S')}")

print("\n=== 1) API Cebraspe ===")
try:
    r = requests.get(API, headers=H, timeout=45)
    print("HTTP", r.status_code, "| bytes:", len(r.content))
    data = r.json()
    print("idEvento:", data.get("idEvento"))
    print("status:", data.get("status"))
    print("isInscricaoAberta:", data.get("isInscricaoAberta"))
    # campos com listas de arquivos
    for chave, valor in data.items():
        if isinstance(valor, list) and valor and isinstance(valor[0], dict):
            print(f"\n-- lista '{chave}': {len(valor)} item(ns)")
            for it in valor:
                resumo = {k: it.get(k) for k in (
                    "titulo", "descricao", "nome", "tipo", "data", "dataPublicacao",
                    "dataHora", "url", "link", "arquivo", "observacao") if k in it}
                print("   ", json.dumps(resumo, ensure_ascii=False)[:600])
    # arquivos de edital explicitamente
    for chave in ("arquivosEdital", "arquivos", "edital", "editals", "arquivosGabarito", "comunicados"):
        if chave in data:
            print(f"\n[{chave}] ->", json.dumps(data[chave], ensure_ascii=False)[:3000])
    # salva payload completo
    from pathlib import Path
    out = Path(__file__).resolve().parents[1] / "dados" / "api-cebraspe-consulta-2026-12-28.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nPayload salvo em:", out)
except Exception as e:  # noqa
    print("ERRO API:", type(e).__name__, e)

print("\n=== 2) Portal Cebraspe (HTML shell) ===")
try:
    r2 = requests.get(PORTAL, headers=H, timeout=45)
    print("HTTP", r2.status_code, "| bytes:", len(r2.content))
    txt = r2.text
    for termo in ("retifica", "Retifica", "Edital nº 2", "Edital n° 2", "comunicado", "Comunicado"):
        print(f"  ocorrências de '{termo}':", txt.count(termo))
except Exception as e:  # noqa
    print("ERRO PORTAL:", type(e).__name__, e)
