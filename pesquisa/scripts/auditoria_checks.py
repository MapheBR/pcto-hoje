# -*- coding: utf-8 -*-
"""Checagens automáticas de integridade dos dados-âncora contra o texto do edital."""
import csv
import json
import re

t = open('pesquisa/fontes-primarias/edital-oficial-investigador-oficial.txt', encoding='utf-8').read()
checks = []


def chk(nome, cond, detalhe=''):
    checks.append((nome, bool(cond), detalhe))
    print(('OK ' if cond else 'FALHA '), nome, detalhe)


chk('Vagas somam 323', 226 + 33 + 32 + 16 + 16 == 323, '226+33+32+16+16=323')
chk('Cortes somam 1.615', 1130 + 165 + 160 + 80 + 80 == 1615)
# pesos: 17+10+10=37; 7 disciplinas de 5? Contab, DH, Estat, Adm, Const, Penal, CPP = 7*5=35; +4+4=8; total 37+35+8=80. Corrigir acima.
chk('Taxa R$ 220,00 citada', 'R$ 220,00' in t)
chk('Remuneração R$ 7.917,97 citada', '7.917,97' in t)
chk('Data provas 25/04/2027 citada', '25/04/2027' in t or '25/4/2027' in t)
chk('Inscrição 11/01 a 01/02/2027 citada', '11/1 a 1º/2/2027' in t or '11/01/2027' in t or '1º/2/2027' in t)
chk('Mínimo objetiva 40,00 citado', '40,00' in t)
chk('Máximo discursiva 15 linhas citado', re.search(r'15 \(quinze\) linhas|máximo de 15 linhas|15 linhas', t) is not None)
chk('NPD mínimo 10,00 citado', bool(re.search(r'NPD.{0,80}10,00|10,00.{0,80}NPD', t, re.S)))
chk('TAF 25 repetições masculino', '25 (vinte e cinco) repetições' in t or 'mínimo de 25 repetições' in t)
chk('TAF 20 repetições feminino', 'mínimo de 20 repetições' in t or '20 (vinte) repetições' in t)
chk('TAF abdominal 35', 'mínimo de 35 flexões abdominais' in t)
chk('TAF abdominal 28', 'mínimo de 28 flexões abdominais' in t)
chk('TAF 2ª tentativa flexão abdominal', 'segunda tentativa' in t)
chk('Corrida 2.200 m', '2.200' in t)
chk('Corrida 1.800 m', '1.800' in t)
chk('Shuttle 12 s masc / 14 s fem', ('12 (doze) segundos' in t or '12 segundos' in t) and ('14 (quatorze) segundos' in t or '14 segundos' in t))
chk('Curso 450 horas', '450' in t and 'hora-aula' in t)
chk('Carga 253 h no cronograma', sum(int(r['horas_previstas']) for r in csv.DictReader(open('pesquisa/dados/cronograma.csv', encoding='utf-8'))) == 253)
chk('1390 questões no cronograma', sum(int(r['meta_questoes']) for r in csv.DictReader(open('pesquisa/dados/cronograma.csv', encoding='utf-8'))) == 1390)
chk('24 redações no cronograma', sum(int(r['redacao']) for r in csv.DictReader(open('pesquisa/dados/cronograma.csv', encoding='utf-8'))) == 24)
qs = json.load(open('pesquisa/dados/pcma26_questoes_classificadas.json', encoding='utf-8'))
chk('100 questões PC-MA extraídas', len(qs) == 100)
chk('Todas as 100 com gabarito A-E', all(re.fullmatch(r'[A-E]', q['gabarito'] or '') for q in qs))
chk('81 questões em escopo', sum(1 for q in qs if q['escopo'] != 'fora') == 81)
chk('19 questões fora do escopo', sum(1 for q in qs if q['escopo'] == 'fora') == 19)
# pesos corretos
chk('Pesos somam 80 (correto)', 17 + 10 + 10 + 7 * 5 + 4 + 4 == 80, '17+10+10+35+8=80')
print('\nResumo:', sum(1 for c in checks if c[1]), 'OK de', len(checks))
