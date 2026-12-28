# -*- coding: utf-8 -*-
import csv
import re
import warnings

import requests

warnings.filterwarnings('ignore')
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36',
                  'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'})
urls = [
    ('Planalto — legislação', 'https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm'),
    ('ALETO — Assembleia Legislativa do TO', 'https://www.al.to.leg.br/'),
    ('ALETO — Lei 4.653/2025 (PDF)', 'https://www.al.to.leg.br/arquivos/lei_4653-2025_74383.PDF'),
    ('Cebraspe — portal', 'https://www.cebraspe.org.br/'),
    ('Cebraspe — evento PC TO 26 Oficial', 'https://www.cebraspe.org.br/concursos/pc_to_26_oficial'),
    ('Cebraspe — evento PC MA 26 Investigador', 'https://www.cebraspe.org.br/concursos/pc_ma_26_investigador'),
    ('Governo do Tocantins', 'https://www.to.gov.br/'),
    ('DOE-TO', 'https://doe.to.gov.br/'),
    ('IBGE', 'https://www.ibge.gov.br/'),
    ('IBGE — Cidades e Estados (TO)', 'https://www.ibge.gov.br/cidades-e-estados/to.html'),
    ('Instituto Natureza do Tocantins (Naturatins)', 'https://naturatins.to.gov.br/'),
    ('IPHAN', 'https://www.gov.br/iphan/pt-br'),
    ('Conselho Federal de Contabilidade (CFC)', 'https://cfc.org.br/'),
    ('Banco Central do Brasil', 'https://www.bcb.gov.br/'),
    ('ANPD — Autoridade Nacional de Proteção de Dados', 'https://www.gov.br/anpd/pt-br'),
    ('NIC.br', 'https://www.nic.br/'),
    ('CGI.br', 'https://www.cgi.br/'),
    ('MDHC — Ministério dos Direitos Humanos e da Cidadania', 'https://www.gov.br/mdh/pt-br'),
    ('Conselho Federal de Psicologia (CFP)', 'https://site.cfp.org.br/'),
    ('Escola Virtual de Governo (ENAP)', 'https://www.gov.br/escolavirtual/pt-br'),
    ('Qconcursos', 'https://www.qconcursos.com/'),
    ('Tec Concursos', 'https://www.tecconcursos.com.br/'),
    ('Gran Cursos Online', 'https://www.grancursosonline.com.br/'),
    ('Estratégia Concursos', 'https://www.estrategiaconcursos.com.br/'),
    ('Manual de Redação da Presidência da República (Planalto)', 'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica'),
]
rows = []
for nome, url in urls:
    row = {'material': nome, 'url': url, 'status_http': '', 'content_type': '', 'titulo': '', 'verificado_em': '28/12/2026', 'situacao': ''}
    try:
        r = s.get(url, timeout=30, verify=False, allow_redirects=True)
        row['status_http'] = r.status_code
        row['content_type'] = (r.headers.get('content-type') or '')[:60]
        if 'pdf' in row['content_type'].lower() or url.lower().endswith('.pdf'):
            row['titulo'] = '(PDF binário) ' + str(len(r.content)) + ' bytes'
        else:
            m = re.search(r'<title[^>]*>(.*?)</title>', r.text, flags=re.I | re.S)
            row['titulo'] = re.sub(r'\s+', ' ', m.group(1)).strip()[:130] if m else ''
        row['situacao'] = 'OK' if r.status_code == 200 else f'HTTP {r.status_code}'
    except Exception as e:
        row['situacao'] = 'ERRO: ' + repr(e)[:100]
    print(row['status_http'], '|', row['material'], '|', row['url'], '|', row['titulo'][:80], '|', row['situacao'])
    rows.append(row)

with open('pesquisa/dados/materiais_verificados.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
