import json
data = json.load(open('pesquisa/dados/bancas_eventos_concursos.json', encoding='utf-8'))
for fase in data:
    print('=== FASE', fase.get('faseEvento'), '===')
    evs = fase.get('eventos', [])
    print('n=', len(evs))
    for e in evs:
        ano = e.get('eventoAno')
        if ano and int(ano) >= 2023:
            print(ano, '|', e.get('eventoNomeAbreviado'), '|', e.get('eventoURL'), '| vagas', e.get('eventoTotalVagas'), '| status', e.get('eventoStatus'))
