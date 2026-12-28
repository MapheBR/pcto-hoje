# -*- coding: utf-8 -*-
"""Extrai 20 questões oficiais da prova CBM-TO 2022 (Cebraspe) compatíveis com o edital PCTO
(Língua Portuguesa 1-10, Matemática 41-45, Conhecimentos do Tocantins 46-50).
Fonte: PDF oficial da prova + gabarito definitivo oficial (baixados do CDN do Cebraspe).
Gera: pesquisa/dados/cbmto22_questoes_classificadas.json
"""
import json
import re
import pymupdf

PROVA = 'pesquisa/fontes-primarias/provas/banca_cbmto22_prova_obj_c1.pdf'
GAB = 'pesquisa/fontes-primarias/provas/banca_cbmto22_gab_def_c1.pdf'
OUT = 'pesquisa/dados/cbmto22_questoes_classificadas.json'

SEC = {1: 'Língua Portuguesa', 41: 'Matemática', 46: 'História e Geografia do Tocantins'}
CLASS = {
    1: ('Língua Portuguesa', 'Compreensão e interpretação de textos', 'Ideias do texto (conhecimento científico x pseudocientífico)', 'analogo', 'CBM-TO 2022; 4 alternativas (A–D) — formato diferente do PCTO (A–E)'),
    2: ('Língua Portuguesa', 'Compreensão e interpretação de textos', 'Julgamento de itens sobre sentidos do texto', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    3: ('Língua Portuguesa', 'Coesão textual', 'Referenciação pronominal', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    4: ('Língua Portuguesa', 'Compreensão e interpretação de textos', 'Inferência do texto', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    5: ('Língua Portuguesa', 'Morfossintaxe', 'Colocação dos pronomes átonos', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    6: ('Língua Portuguesa', 'Morfossintaxe', 'Concordância verbal e nominal', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    7: ('Língua Portuguesa', 'Reescrita de frases e parágrafos', 'Substituição de vocábulo sem alteração de sentido', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    8: ('Língua Portuguesa', 'Reescrita de frases e parágrafos', 'Reescrita com correção gramatical', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    9: ('Língua Portuguesa', 'Compreensão e interpretação de textos', 'Sentido de vocábulo no contexto', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    10: ('Língua Portuguesa', 'Correspondência oficial', 'Manual de Redação da Presidência da República — jargão burocrático', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    42: ('Matemática e Raciocínio Lógico', 'Razões e proporções', 'Crescimento de área de incêndio (proporção/regra de três)', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    43: ('Matemática e Raciocínio Lógico', 'Princípios de contagem', 'Combinação de equipes', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    44: ('Matemática e Raciocínio Lógico', 'Sistema legal de medidas', 'Conversão de volume (litros/m³)', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    45: ('Matemática e Raciocínio Lógico', 'Problemas aritméticos, geométricos e matriciais', 'Escada e ângulo de 30° (geometria)', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    46: ('História e Geografia do Tocantins', 'Clima, vegetação, hidrografia, relevo', 'Aspectos físicos do Tocantins (Cerrado, clima, recursos hídricos)', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    47: ('História e Geografia do Tocantins', 'Matriz produtiva', 'MATOPIBA e agropecuária no Tocantins', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    48: ('História e Geografia do Tocantins', 'Movimento separatista', 'BR-153 e transformações socioeconômicas no Tocantins', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    49: ('História e Geografia do Tocantins', 'Criação do Estado', 'Processo de criação do Estado do Tocantins', 'analogo', 'CBM-TO 2022; 4 alternativas'),
    50: ('História e Geografia do Tocantins', 'Matriz produtiva', 'Cadeias e arranjos produtivos do Tocantins', 'analogo', 'CBM-TO 2022; 4 alternativas'),
}


def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'CEBRASPE\s*[–-]\s*CBMTO\s*[–-]\s*Edital:\s*2022', ' ', s)
    s = re.sub(r'CEBRASPE\s*[–-]\s*CBMTO\s*[–-]\s*Edital:\s*2022', ' ', s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()


def parse_gab():
    full = '\n'.join(p.get_text() for p in pymupdf.open(GAB))
    toks = [re.sub(r'\s+', '', t) for t in full.splitlines()]
    letters = [t for t in toks if re.fullmatch(r'[A-DX]', t)]
    print('gabarito letras encontradas:', len(letters), ''.join(letters[:50]))
    # o PDF pode conter letras de cabeçalho; usar as 50 primeiras letras após os números?
    if len(letters) < 50:
        raise ValueError('gabarito incompleto')
    # No PDF deste gabarito, as letras das respostas aparecem em sequência (1..50) antes do rodapé.
    return letters[:50]


def parse_prova():
    full = '\n'.join(p.get_text() for p in pymupdf.open(PROVA))
    ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,2})\s*$', full))
    out = {}
    for i, m in enumerate(ms):
        num = int(m.group(1))
        if num not in CLASS:
            continue
        start = m.end()
        end = ms[i + 1].start() if i + 1 < len(ms) else len(full)
        body = full[start:end]
        # localizar opções A-D em ordem (usar última ocorrência de A que permita B,C,D)
        pats = {L: re.compile(r'(?m)^[ \t]*' + L + r'[ \t]+(?=\S)') for L in 'ABCD'}
        a_cands = list(pats['A'].finditer(body))
        chosen = None
        for am in reversed(a_cands):
            pos = {'A': (am.start(), am.end())}
            cur = am.end()
            ok = True
            for L in 'BCD':
                f = pats[L].search(body, cur)
                if not f:
                    ok = False
                    break
                pos[L] = (f.start(), f.end())
                cur = f.end()
            if ok:
                chosen = pos
                break
        if not chosen:
            raise ValueError(f'opções não encontradas Q{num}')
        comando = clean(body[:chosen['A'][0]])
        opcoes = {}
        for j, L in enumerate('ABCD'):
            s = chosen[L][1]
            e = chosen['ABCD'[j + 1]][0] if j < 3 else len(body)
            opcoes[L] = clean(body[s:e])
        out[num] = {'comando': comando, 'opcoes': opcoes}
    return out


def main():
    gab = parse_gab()
    prov = parse_prova()
    print('questões extraídas:', len(prov))
    result = []
    for num in sorted(CLASS):
        d, assunto, sub, esc, just = CLASS[num]
        q = prov[num]
        # limpar cabeçalhos/rodapés que possam ter entrado nas opções
        for L in list(q['opcoes']):
            q['opcoes'][L] = re.sub(r'\s*Espaço livre.*$', '', q['opcoes'][L]).strip()
            q['opcoes'][L] = re.sub(r'\s*795001.*$', '', q['opcoes'][L]).strip()
        result.append({
            'grupo': 1, 'numero': num, 'secao': SEC[max(k for k in SEC if k <= num)],
            'disciplina_pcto': d, 'assunto_pcto': assunto, 'subtopico_pcto': sub,
            'escopo': esc, 'justificativa_classificacao': just,
            'comando': q['comando'], 'opcoes': q['opcoes'], 'gabarito': gab[num - 1],
            'parse_ok': all(q['opcoes'].values()) and bool(q['comando']),
        })
    json.dump(result, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('gerado', OUT, '| parse_ok:', sum(1 for r in result if r['parse_ok']), '/', len(result))
    for r in result[:3] + result[-2:]:
        print(r['numero'], r['disciplina_pcto'], r['gabarito'], '|', r['comando'][:80], '| A:', r['opcoes'].get('A', '')[:50])


if __name__ == '__main__':
    main()
