import json
d = json.load(open('pesquisa/dados/eventos_cebraspe/CBM_TO_22.json', encoding='utf-8'))
for a in (d.get('arquivosEdital') or []):
    desc = a.get('descricaoArquivo') or ''
    if 'nº 1 ' in desc or 'nº 1 –' in desc or 'nº 1 -' in desc or 'Abertura' in desc or 'ABERTURA' in desc:
        print(a.get('dataArquivo'), '|', desc[:140], '|', a.get('nomeArquivo'))
