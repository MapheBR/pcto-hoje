import re, requests
js = requests.get('https://www.cebraspe.org.br/concursos/static/js/main.ec8dbc70.chunk.js', timeout=60, headers={'User-Agent':'Mozilla/5.0'}).text
print(len(js))
for m in re.finditer(r'eventoURL', js):
    print('---'); print(js[max(0,m.start()-300):m.start()+400].replace('\n',' '))
