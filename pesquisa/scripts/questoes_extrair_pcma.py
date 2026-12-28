# -*- coding: utf-8 -*-
"""Extrai questões e gabaritos oficiais da prova PC-MA 2026 (Oficial Investigador) do Cebraspe.
Fonte: PDFs oficiais baixados em pesquisa/fontes-primarias/provas/.
Gera: pesquisa/dados/questoes_mapeadas.csv e pesquisa/dados/pcma26_questoes_extraidas.json
"""
import csv
import json
import re

import pymupdf

BASE = 'pesquisa/fontes-primarias/provas/'
OUT_CSV = 'pesquisa/dados/questoes_mapeadas.csv'
OUT_JSON = 'pesquisa/dados/pcma26_questoes_extraidas.json'
URL_EDITAL_EVENTO = 'https://www.cebraspe.org.br/concursos/pc_ma_26_investigador'

FILES = {
    1: [('prova', 'banca_pcma26_investigador_prova_obj_g1.pdf'), ('gab', 'banca_pcma26_investigador_gab_prelim_g1.pdf')],
    2: [('prova', 'banca_pcma26_investigador_prova_obj_g2.pdf'), ('gab', 'banca_pcma26_investigador_gab_prelim_g2.pdf')],
}

SECTIONS = [
    'LÍNGUA PORTUGUESA', 'INFORMÁTICA', 'RACIOCÍNIO LÓGICO', 'CONTABILIDADE', 'ESTATÍSTICA',
    'ADMINISTRAÇÃO', 'LEGISLAÇÃO E CONHECIMENTOS REGIONAIS', 'HISTÓRICOS E GEOGRÁFICOS',
    'DIREITO PENAL', 'DIREITO PROCESSUAL PENAL', 'DIREITO ADMINISTRATIVO', 'DIREITO CONSTITUCIONAL',
    'LEGISLAÇÃO ESPECIAL', 'DIREITO HUMANOS', 'MEDICINA LEGAL', 'CRIMINOLOGIA',
]

# Mapa seção PC-MA -> disciplina da matriz PCTO (ou None se não há equivalente direto)
MAP_DISC = {
    'LÍNGUA PORTUGUESA': 'Língua Portuguesa',
    'INFORMÁTICA': 'Informática',
    'RACIOCÍNIO LÓGICO': 'Matemática e Raciocínio Lógico',
    'CONTABILIDADE': 'Contabilidade Geral',
    'ESTATÍSTICA': 'Estatística',
    'ADMINISTRAÇÃO': None,
    'LEGISLAÇÃO E CONHECIMENTOS REGIONAIS': 'História e Geografia do Tocantins',
    'HISTÓRICOS E GEOGRÁFICOS': 'História e Geografia do Tocantins',
    'DIREITO PENAL': 'Noções de Direito Penal',
    'DIREITO PROCESSUAL PENAL': 'Noções de Direito Processual Penal',
    'DIREITO ADMINISTRATIVO': 'Noções de Direito Administrativo',
    'DIREITO CONSTITUCIONAL': 'Noções de Direito Constitucional',
    'LEGISLAÇÃO ESPECIAL': 'Legislação Especial',
    'DIREITO HUMANOS': 'Direitos Humanos',
    'MEDICINA LEGAL': None,
    'CRIMINOLOGIA': None,
}


def pdf_text(fname):
    doc = pymupdf.open(BASE + fname)
    return '\n'.join(p.get_text() for p in doc)


def parse_gab(fname, expected):
    txt = pdf_text(fname)
    tokens = [t.strip() for t in txt.splitlines() if t.strip()]
    letters = [t for t in tokens if re.fullmatch(r'[A-E]', t)]
    if len(letters) < expected:
        raise ValueError(f'gabarito {fname}: {len(letters)} letras < {expected}')
    return letters[:expected]


def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'CEBRASPE\s*[–-]\s*PC/MA\s*[–-]\s*Edital:\s*2026', ' ', s)
    s = re.sub(r'--\s*GRUPO[^-]*--', ' ', s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()


def parse_prova(fname):
    txt = pdf_text(fname)
    # localizar cabeçalhos de seção (linhas exatas)
    line_positions = []
    offset = 0
    for line in txt.splitlines(keepends=True):
        s = line.strip()
        if s in SECTIONS:
            line_positions.append((offset, s))
        offset += len(line)
    # blocos de questão
    ms = list(re.finditer(r'(?im)^\s*QUEST[ÃA]O\s+(\d{1,3})\s*$', txt))
    questions = []
    for i, m in enumerate(ms):
        num = int(m.group(1))
        start = m.end()
        end = ms[i + 1].start() if i + 1 < len(ms) else len(txt)
        body = txt[start:end]
        # cabeçalho da próxima questão pode ter ficado de fora; ok
        # descobrir seção: última seção antes do início da questão
        sec = None
        for pos, name in line_positions:
            if pos < m.start():
                sec = name
            else:
                break
        # separar enunciado e opções A-E
        first_opt = None
        for om in re.finditer(r'(?m)^\s*([A-E])\s+', body):
            # exigir que a opção A seja a primeira; pegar A e depois B,C,D,E em ordem
            pass
        # Estratégia robusta: localizar candidatos de A no início de linha e escolher o
        # ÚLTIMO candidato a partir do qual existam B, C, D e E em ordem (evita confundir
        # comandos que começam com "A respeito..." / "A partir..." com a opção A).
        pats = {L: re.compile(r'(?m)^[ \t]*' + L + r'(?:[ \t]+(?=\S)|[ \t]*(?=\n))') for L in 'ABCDE'}
        a_cands = [mm for mm in pats['A'].finditer(body)]
        chosen = None
        for am in reversed(a_cands):
            pos = {'A': (am.start(), am.end())}
            cur = am.end()
            valid = True
            for L in 'BCDE':
                found = pats[L].search(body, cur)
                if not found:
                    valid = False
                    break
                pos[L] = (found.start(), found.end())
                cur = found.end()
            if valid:
                chosen = pos
                break
        if chosen:
            command = body[:chosen['A'][0]]
            opts = {}
            for j, letter in enumerate('ABCDE'):
                s = chosen[letter][1]
                e = chosen['ABCDE'[j + 1]][0] if j < 4 else len(body)
                opts[letter] = clean(body[s:e])
            ok = True
        else:
            command = body
            opts = {}
            ok = False
        questions.append({
            'grupo': 1 if num <= 45 else 2,
            'numero': num,
            'secao': sec,
            'disciplina_pcto': MAP_DISC.get(sec, None) if sec else None,
            'comando': clean(command),
            'opcoes': opts,
            'parse_ok': bool(ok and len(opts) == 5 and all(opts.values())),
        })
    return questions


def main():
    all_q = []
    for g in (1, 2):
        prova_file = dict(FILES[g])['prova']
        gab_file = dict(FILES[g])['gab']
        qs = parse_prova(prova_file)
        expected = 45 if g == 1 else 55
        if len(qs) != expected:
            print(f'AVISO grupo {g}: {len(qs)} questões encontradas (esperado {expected})')
        gab = parse_gab(gab_file, expected)
        gab_map = {q['numero']: gab[i] for i, q in enumerate(sorted(qs, key=lambda x: x['numero']))}
        for q in qs:
            q['gabarito'] = gab_map.get(q['numero'])
            q['prova_id'] = 'PC-MA-2026-OFICIAL-INVESTIGADOR'
        all_q.extend(qs)
    all_q.sort(key=lambda x: x['numero'])
    print('Total questões:', len(all_q), '| parse_ok:', sum(q['parse_ok'] for q in all_q))
    from collections import Counter
    print('Por seção:')
    for k, v in Counter((q['secao'] or 'SEM SECAO') for q in all_q).items():
        print(f'  {k}: {v}')
    bad = [q['numero'] for q in all_q if not q['parse_ok']]
    print('Sem parse completo:', bad)
    json.dump(all_q, open(OUT_JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

    cols = ['id_prova', 'ano', 'banca', 'cargo', 'disciplina', 'topico_edital', 'subtopico', 'id_questao',
            'gabarito', 'formato', 'fonte_url', 'observacoes']
    with open(OUT_CSV, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for q in all_q:
            w.writerow({
                'id_prova': q['prova_id'],
                'ano': 2026,
                'banca': 'Cebraspe',
                'cargo': 'Oficial Investigador de Polícia (PC/MA)',
                'disciplina': q['secao'] or 'não identificada',
                'topico_edital': q['disciplina_pcto'] or 'sem equivalente direto no edital PCTO',
                'subtopico': q['comando'][:180].replace('\n', ' '),
                'id_questao': q['numero'],
                'gabarito': q['gabarito'] or '',
                'formato': 'múltipla escolha A-E (5 opções, uma correta)',
                'fonte_url': URL_EDITAL_EVENTO,
                'observacoes': ('parse_ok' if q['parse_ok'] else 'REVISAR: parsing incompleto') + f"; grupo {q['grupo']}; seção PC-MA: {q['secao']}",
            })
    print('Gravado', OUT_CSV, 'e', OUT_JSON)


if __name__ == '__main__':
    main()
