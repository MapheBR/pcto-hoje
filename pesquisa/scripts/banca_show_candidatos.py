import json, re
def show(ev, pat=None, only_pdf=True):
    d = json.load(open(f'pesquisa/dados/eventos_cebraspe/{ev}.json', encoding='utf-8'))
    print('='*80); print(ev, '|', d.get('eventoNomeCompleto'), '|', d.get('eventoAno'))
    for kind in ['arquivosEdital','arquivosGabarito']:
        arr = d.get(kind) or []
        print(' --', kind, len(arr))
        for a in arr:
            desc = a.get('descricaoArquivo') or ''
            if only_pdf and a.get('tipoExtensaoArquivo') != '_.pdf':
                continue
            if pat and not re.search(pat, desc, re.I):
                continue
            print('   ', a.get('dataArquivo'), '|', desc[:130], '|', a.get('nomeArquivo'))
show('PF_25', r'(Abertura|PROVA OBJETIVA|PROVA DISCURSIVA|GABARITO DEFINITIVO|PADRÃO DEFINITIVO)')
show('PC_CE_25_DELEGADO', r'(Abertura|PROVA OBJETIVA|PROVA DISCURSIVA|GABARITO DEFINITIVO|PADRÃO DEFINITIVO)')
show('PC_PE_26', r'Abertura')
show('PC_MG_25_TPAG', r'Abertura')
