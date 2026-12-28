import json
for ev in ['CBM_TO_22','CBM_TO_21']:
    d = json.load(open(f'pesquisa/dados/eventos_cebraspe/{ev}.json', encoding='utf-8'))
    print('='*80); print(ev)
    for a in (d.get('arquivosEdital') or [])[:8]:
        print('  ED:', a.get('dataArquivo'), '|', (a.get('descricaoArquivo') or '')[:120], '|', a.get('nomeArquivo'))
    for a in (d.get('arquivosGabarito') or [])[:12]:
        print('  GAB:', a.get('dataArquivo'), '|', (a.get('descricaoArquivo') or '')[:120], '|', a.get('nomeArquivo'))
