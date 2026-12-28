# -*- coding: utf-8 -*-
import re
import requests

urls = [
    'https://www.cursoemvideo.com/cursos/',
    'https://www.cursoemvideo.com/curso/excell/',
    'https://www.escolavirtual.gov.br/',
    'https://www.escolavirtual.gov.br/catalogo',
    'https://pt.khanacademy.org/math/statistics-probability',
    'https://pt.khanacademy.org/math',
    'https://www.youtube.com/professornoslen',
    'https://www.youtube.com/@ProfessorNoslen',
    'https://www.dizerodireito.com.br/',
    'https://buscadordizerodireito.com.br/',
    'https://www.cert.br/',
    'https://www.planalto.gov.br/ccivil_03/leis/l5172.htm',
    'https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/d9983.htm',
    'https://www.gov.br/planalto/pt-br',
    'https://www.gov.br/planalto/pt-br/assessoria-de-imprensa',
    'https://www.in.gov.br/',
    'https://www.ibge.gov.br/cidades-e-estados/to.html',
    'https://www.gov.br/ibge/pt-br',
    'https://www.gov.br/mdh/pt-br/navegue-por-temas/direitos-humanos',
    'https://www.gov.br/mj/pt-br',
]
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'})
for u in urls:
    try:
        r = s.get(u, timeout=25, allow_redirects=True)
        title = re.search(r'<title[^>]*>(.*?)</title>', r.text, re.S | re.I)
        title = re.sub(r'\s+', ' ', title.group(1)).strip()[:90] if title else ''
        print(r.status_code, '|', r.url[:90], '|', title)
    except Exception as e:
        print('ERR', '|', u, '|', repr(e)[:100])
