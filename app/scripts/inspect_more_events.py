# -*- coding: utf-8 -*-
import json
import os
import re

files = ['CBM_TO_21.json', 'PC_MA_26_DELEGADO.json', 'PC_PE_26.json', 'PC_MA_26_INVESTIGADOR.json', 'PC_AL_26.json']
for fn in files:
    path = 'pesquisa/dados/eventos_cebraspe/' + fn
    if not os.path.exists(path):
        print('MISSING', fn)
        continue
    ev = json.load(open(path, encoding='utf-8'))
    print('=' * 30, fn, '|', ev.get('eventoURL'), '|', ev.get('eventoNomeCompleto'), '| ano', ev.get('eventoAno'))
    for key in ('arquivosGabarito', 'arquivosEdital'):
        arr = ev.get(key) or []
        print(' ', key, len(arr))
        for a in arr[:20]:
            desc = (a.get('descricaoArquivo') or '')
            if re.search(r'PROVA|GABARITO|OBJETIVA|PADR', desc, re.I):
                print('   ', desc[:90], '|', a.get('nomeArquivo'))
