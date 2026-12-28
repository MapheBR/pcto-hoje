# -*- coding: utf-8 -*-
import re
import warnings

import requests

warnings.filterwarnings('ignore')
s = requests.Session()
s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36'})
for url in ['https://doe.to.gov.br/', 'https://doe.to.gov.br/diario', 'https://www.diariooficial.to.gov.br/']:
    try:
        r = s.get(url, timeout=40, verify=False, allow_redirects=True)
        print('URL', url, '->', r.status_code, r.url, 'len', len(r.text))
        links = re.findall(r'href=["\']([^"\']+)["\']', r.text)
        for l in list(dict.fromkeys(links))[:60]:
            if 'diario' in l or 'edicao' in l or 'download' in l or l.startswith('/'):
                print('  ', l)
        for m in re.finditer(r'(\d{2}/\d{2}/\d{4})', r.text):
            print('   data:', m.group(1), '::', re.sub(r'\s+', ' ', r.text[max(0, m.start()-100):m.start()+120])[:220])
            break
    except Exception as e:
        print('URL', url, 'ERRO', repr(e)[:200])
