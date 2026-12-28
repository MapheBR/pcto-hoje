# -*- coding: utf-8 -*-
import requests
s = requests.Session(); s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36'})
urls = [
 'https://portaldalegislacao.presidencia.gov.br/assets/docs/manual-de-redacao.pdf',
 'https://www.gov.br/pt-br/servicos/consultar-o-manual-de-redacao-da-presidencia-da-republica',
 'https://www4.planalto.gov.br/centrodeestudos/pages/assuntos/manual-de-redacao-da-presidencia-da-republica.html',
]
for u in urls:
    try:
        r = s.get(u, timeout=30, allow_redirects=True)
        print(r.status_code, len(r.content), r.headers.get('content-type'), '|', r.url)
        if 'pdf' in (r.headers.get('content-type') or '').lower() and r.content[:4] == b'%PDF':
            open('pesquisa/fontes-primarias/legislacao/manual_redacao_pr.pdf', 'wb').write(r.content)
            print('salvo manual_redacao_pr.pdf')
    except Exception as e:
        print('ERR', u, repr(e)[:80])
