import json, re
data = json.load(open('pesquisa/dados/bancas_eventos_concursos.json', encoding='utf-8'))
rows = []
for fase in data:
    for e in fase.get('eventos', []):
        rows.append((fase.get('faseEvento'), e.get('eventoAno'), e.get('eventoNomeAbreviado'), e.get('eventoURL'), e.get('eventoTotalVagas'), e.get('eventoStatus'), e.get('periodoInscricao')))
print('TOTAL', len(rows))
kw = re.compile(r'PC|POL|PRF|PF|PENAL|DELEG|PERITO|INVEST|ESCRAV|PM |PM_|BM|BOMBEIRO|SEGUR|SSP|SESP|DPF|DPRF|DEPEN|SENASP|AGENTE|CARREIRA', re.I)
for r in rows:
    if r[1] and int(r[1]) >= 2021 and kw.search(r[2] or ''):
        print(r)
