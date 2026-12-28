import requests, json, sys
s = requests.Session(); s.headers.update({'User-Agent':'Mozilla/5.0','Accept':'application/json'})
for url in ['https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos',
            'https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos/fase/encerrado',
            'https://apis.cebraspe.org.br/cebraspe/eventos/tipo/concursos/fase/andamento']:
    r = s.get(url, timeout=60)
    print('URL', url, 'STATUS', r.status_code, 'LEN', len(r.content), r.headers.get('content-type'))
    print(r.text[:500])
    if r.status_code == 200:
        fn = 'pesquisa/dados/bancas_eventos_' + url.rstrip('/').split('/')[-1] + '.json'
        open(fn,'wb').write(r.content)
        print('saved', fn)
