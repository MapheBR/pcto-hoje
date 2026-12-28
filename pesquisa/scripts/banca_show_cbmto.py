import json, re
for ev in ['CBM_TO_22','CBM_TO_21','PC_PE_23','PC_MG_25_TPAG']:
    d = json.load(open(f'pesquisa/dados/eventos_cebraspe/{ev}.json', encoding='utf-8'))
    print('='*80); print(ev, '|', d.get('eventoNomeCompleto'), '|', d.get('eventoAno'), '| vagas', d.get('eventoTotalVagas'))
    for a in (d.get('arquivosEdital') or []):
        if a.get('tipoExtensaoArquivo') == '_.pdf' and re.search(r'abertura|retifica', a.get('descricaoArquivo') or '', re.I):
            print('  ED:', a.get('dataArquivo'), '|', a.get('descricaoArquivo')[:120], '|', a.get('nomeArquivo'))
