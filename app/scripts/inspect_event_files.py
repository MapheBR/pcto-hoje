# -*- coding: utf-8 -*-
import json

ev = json.load(open('pesquisa/dados/eventos_cebraspe/CBM_TO_22.json', encoding='utf-8'))
print(type(ev), list(ev.keys())[:10] if isinstance(ev, dict) else len(ev))
# procurar listas de arquivos
def walk(obj, path=''):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('arquivosGabarito', 'arquivosEdital') and isinstance(v, list):
                print('==', path + '/' + k, len(v))
                for a in v:
                    print('  ', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'), '|', a.get('dataArquivo'))
            else:
                walk(v, path + '/' + k)
    elif isinstance(obj, list):
        for i, x in enumerate(obj[:5]):
            walk(x, path + f'[{i}]')
walk(ev)
