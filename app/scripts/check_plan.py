# -*- coding: utf-8 -*-
import collections
import json

p = json.load(open('app/data/plano.json', encoding='utf-8'))
print(p['meta'])
for s in p['semanas'][:2] + p['semanas'][13:14]:
    print('== Semana', s['semana'], s['horas'], 'h')
    for d, info in s['dias'].items():
        parts = []
        for a in info['atividades']:
            sub = '/' + a['subtipo'] if a.get('subtipo') else ''
            parts.append(f"{a['tipo']}{sub} {a['minutos']}m {a['titulo'][:46]}")
        print(' ', d, info['minutos'], '|', '; '.join(parts))
c = collections.Counter()
reds = []
taf_min = 0
for s in p['semanas']:
    for d, info in s['dias'].items():
        for a in info['atividades']:
            if a['tipo'] == 'taf':
                c[a.get('subtipo')] += 1
                taf_min += a['minutos']
            if a['tipo'] == 'redacao':
                reds.append((d, a['redacao_num'], a['tema_titulo']))
print('TAF:', dict(c), 'min total', taf_min)
print('Redações:', len(reds), reds[:3], reds[-2:])
# checar que cada semana tem 6 dias de TAF (5 diários + 1 corrida na quarta)
for s in p['semanas']:
    for d, info in s['dias'].items():
        taf = [a for a in info['atividades'] if a['tipo'] == 'taf']
        assert len(taf) == 1, (s['semana'], d, taf)
print('OK: um bloco TAF por dia (diário ou corrida na quarta).')
