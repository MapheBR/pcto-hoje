import json, glob, os, re
for fn in sorted(glob.glob('pesquisa/dados/eventos_cebraspe/*.json')):
    d = json.load(open(fn, encoding='utf-8'))
    ev = os.path.basename(fn)[:-5]
    print('='*90)
    print(ev, '|', d.get('eventoNomeCompleto'), '| ano', d.get('eventoAno'), '| vagas', d.get('eventoTotalVagas'), '| status', d.get('eventoStatus'))
    ed = d.get('arquivosEdital') or []
    ab = [a for a in ed if re.search(r'abertura', (a.get('descricaoArquivo') or ''), re.I) and (a.get('tipoExtensaoArquivo')=='_.pdf')]
    for a in ab:
        print('  ABERTURA:', a.get('dataArquivo'), '|', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'))
    g = d.get('arquivosGabarito') or []
    print('  GABARITOS n=', len(g))
    for a in g:
        print('    G:', a.get('dataArquivo'), '|', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'))
