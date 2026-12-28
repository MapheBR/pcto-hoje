# -*- coding: utf-8 -*-
"""
metodologia_baixar_padroes.py
Baixa exemplos reais de 'padrão de resposta' de prova discursiva publicados pelo Cebraspe
(URLs localizadas em busca web em 28/12/2026) e extrai o texto para conferência.

Saída: pesquisa/dados/metodologia_padroes/*.txt
Uso: PowerShell com $env:PYTHONIOENCODING='utf-8'
"""
import os
import time
import requests
from pypdf import PdfReader

OUT = os.path.join("pesquisa", "dados", "metodologia_padroes")
os.makedirs(OUT, exist_ok=True)

# nome local -> URL (verificadas por download nesta data)
ALVOS = {
    "pc_al_26_agente_padrao_resposta": "https://cdn.cebraspe.org.br/concursos/PC_AL_26/arquivos/0899AD5CFAAD740D83CDB823F21456E447C1CF1F95D74D3E2C1C4F20C49C54F8.pdf",
    "pf_21_demais_cargos_padrao_preliminar": "https://cdn.cebraspe.org.br/concursos/pf_21/arquivos/PF_21_PADRO_PRELIMINAR_DE_RESPOSTA_DEMAIS_CARGOS.PDF",
    "seduc_al_26_padrao_definitivo": "https://cdn.cebraspe.org.br/concursos/SEDUC_AL_26/arquivos/9DE5A2A09DFA527B96AEDBB3838F7B448A59C7E4A2564F4A5778CA44B8613573.pdf",
    "fub_22_padrao_definitivo_ns": "https://cdn.cebraspe.org.br/concursos/FUB_22/arquivos/FUB_22_PADRO_DE_RESPOSTA_DEFINITIVO_NS.PDF",
}

s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (pesquisa academica PCTO)"})

for nome, url in ALVOS.items():
    pdf_path = os.path.join(OUT, nome + ".pdf")
    txt_path = os.path.join(OUT, nome + ".txt")
    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 5000:
        print(f"[ja existe] {nome} ({os.path.getsize(pdf_path)} bytes)")
    else:
        ok = False
        for tentativa in range(3):
            try:
                with s.get(url, timeout=90) as r:
                    print(f"[GET] {nome} status={r.status_code} content-type={r.headers.get('content-type')} len={r.headers.get('content-length')}")
                    if r.status_code == 200 and "pdf" in (r.headers.get("content-type") or "").lower():
                        with open(pdf_path, "wb") as f:
                            f.write(r.content)
                        ok = True
                        break
            except Exception as e:
                print("  erro:", repr(e)[:160])
            time.sleep(2)
        if not ok:
            print(f"  FALHOU: {nome}")
            continue
    try:
        reader = PdfReader(pdf_path)
        partes = []
        for i, page in enumerate(reader.pages, start=1):
            t = (page.extract_text() or "").strip()
            if t:
                partes.append(f"\n===== PAGINA {i} =====\n{t}")
        texto = "\n".join(partes)
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(texto)
        print(f"[ok] {nome}: {len(reader.pages)} paginas, {len(texto)} chars -> {txt_path}")
    except Exception as e:
        print(f"[erro extract] {nome}: {e!r}")
