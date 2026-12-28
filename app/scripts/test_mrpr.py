# -*- coding: utf-8 -*-
import requests

s = requests.Session(); s.headers.update({'User-Agent': 'Mozilla/5.0'})
cands = [
    'https://www.planalto.gov.br/ccivil_03/manual/manual.htm',
    'https://www.planalto.gov.br/ccivil_03/manual/manual.pdf',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-e-da-vice-presidencia',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-1',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-2',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-3',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-4',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-5',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica-e-da-vice-presidencia',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica/view',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica/@@download/file',
]
for u in cands:
    try:
        r = s.get(u, timeout=20, allow_redirects=True)
        print(r.status_code, len(r.content), r.headers.get('content-type'), '|', r.url)
    except Exception as e:
        print('ERR', u, repr(e)[:60])
