# -*- coding: utf-8 -*-
"""Extrai 4 questões oficiais de Conhecimentos do Tocantins da prova CBM-TO 2021 (Cargo 1, Cebraspe).
Q48 depende de figura/mapa e foi descartada. Fonte: PDF oficial + gabarito definitivo oficial.
Gera: pesquisa/dados/cbmto21_questoes_classificadas.json
"""
import json
import re
import pymupdf

PROVA = 'pesquisa/fontes-primarias/provas/banca_cbmto21_prova_c1.pdf'
GAB = 'pesquisa/fontes-primarias/provas/banca_cbmto21_gab_c1.pdf'
OUT = 'pesquisa/dados/cbmto21_questoes_classificadas.json'
J = 'CBM-TO 2021; 4 alternativas (A–D) — formato diferente do PCTO (A–E); gabarito definitivo oficial'
CLASS = {
    46: ('História e Geografia do Tocantins', 'Movimento separatista', 'Economia do norte goiano e formação regional', J),
    47: ('História e Geografia do Tocantins', 'Movimento separatista', 'Início do movimento separatista norte/sul de Goiás', J),
    49: ('História e Geografia do Tocantins', 'Povos indígenas e comunidades quilombolas', 'Povos indígenas no Tocantins', J),
    50: ('História e Geografia do Tocantins', 'Clima, vegetação, hidrografia, relevo', 'Domínios fitogeográficos e clima do Tocantins', J),
}


def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'CEBRASPE\s*[–-]\s*CBMTO\s*[–-]\s*Edital:\s*2021', ' ', s)
    s = re.sub(r'-- PROVA DE REDAÇÃO --.*', ' ', s, flags=re.S)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()


def parse_gab():
    full = '\n'.join(p.get_text() for p in pymupdf.open(GAB))
    toks = [re.sub(r'\s+', '', t) for t in full.splitlines()]
    letters = [t for t in toks if re.fullmatch(r'[A-DX]', t)]
    print('gabarito letras:', len(letters), ''.join(letters[:50]))
    return letters[:50]


def main():
    gab = parse_gab()
    full = '\n'.join(p.get_text() for p in pymupdf.open(PROVA))
    ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,2})\s*$', full))
    out = []
    for i, m in enumerate(ms):
        num = int(m.group(1))
        if num not in CLASS:
            continue
        start = m.end(); end = ms[i + 1].start() if i + 1 < len(ms) else len(full)
        body = full[start:end]
        pats = {L: re.compile(r'(?m)^[ \t]*' + L + r'[ \t]+(?=\S)') for L in 'ABCD'}
        a_cands = list(pats['A'].finditer(body))
        chosen = None
        for am in reversed(a_cands):
            pos = {'A': (am.start(), am.end())}; cur = am.end(); ok = True
            for L in 'BCD':
                f = pats[L].search(body, cur)
                if not f:
                    ok = False; break
                pos[L] = (f.start(), f.end()); cur = f.end()
            if ok:
                chosen = pos; break
        if not chosen:
            print('SEM OPÇÕES Q', num); continue
        comando = clean(body[:chosen['A'][0]])
        opcoes = {}
        for j, L in enumerate('ABCD'):
            s = chosen[L][1]; e = chosen['ABCD'[j + 1]][0] if j < 3 else len(body)
            opcoes[L] = clean(body[s:e])
        for L in opcoes:
            opcoes[L] = re.sub(r'\s*CEBRASPE – CBMTO – Edital: 2021.*$', '', opcoes[L]).strip()
            opcoes[L] = re.sub(r'\s*Espaço livre.*$', '', opcoes[L]).strip()
        d, assunto, sub, just = CLASS[num]
        ok = bool(comando) and all(opcoes.values())
        out.append({'grupo': 1, 'numero': num, 'secao': 'Conhecimentos acerca do Estado do Tocantins',
                    'disciplina_pcto': d, 'assunto_pcto': assunto, 'subtopico_pcto': sub, 'escopo': 'analogo',
                    'justificativa_classificacao': just, 'comando': comando, 'opcoes': opcoes,
                    'gabarito': gab[num - 1], 'parse_ok': ok})
        print('Q', num, gab[num - 1], 'ok=', ok, '|', assunto, '|', comando[:90])
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('gerado', OUT, len(out), 'parse_ok', sum(1 for x in out if x['parse_ok']))


if __name__ == '__main__':
    main()
