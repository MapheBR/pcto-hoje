# -*- coding: utf-8 -*-
import re
import requests

s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0'})
js = s.get('https://www.cebraspe.org.br/concursos/static/js/main.ec8dbc70.chunk.js', timeout=90).text
for m in re.finditer(r'cebraspe\.org\.br/cebraspe/eventos', js):
    print('CTX ::', js[max(0, m.start()-500):m.start()+700].replace('\n', ' '))
    print('-----')
for m in list(re.finditer(r'componentDidMount', js))[:2]:
    print('DIDMOUNT ::', js[m.start():m.start()+1500].replace('\n', ' '))
    print('-----')
