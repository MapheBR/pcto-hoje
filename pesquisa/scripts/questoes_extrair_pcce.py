# -*- coding: utf-8 -*-
"""Extrai questões oficiais A–E da prova PC-CE 2025 (Delegado, Cebraspe) compatíveis com o edital PCTO.
Fonte: PDF oficial da prova + gabarito definitivo oficial (baixados do Cebraspe).
Gera: pesquisa/dados/pcce25_questoes_classificadas.json
"""
import json
import re
import pymupdf

PROVA = 'pesquisa/fontes-primarias/provas/banca_pcce25_delegado_prova_obj.pdf'
GAB = 'pesquisa/fontes-primarias/provas/banca_pcce25_delegado_gab_def.pdf'
OUT = 'pesquisa/dados/pcce25_questoes_classificadas.json'

J = 'PC-CE 2025 Delegado; 5 alternativas A–E; banca e conteúdo análogos'
CLASS = {
    2: ('Noções de Direito Constitucional', 'Organização político-administrativa', 'Competência legislativa concorrente — lei estadual sobre procedimento', 'analogo', J),
    6: ('Noções de Direito Constitucional', 'Poder Legislativo', 'Processo legislativo — PEC e PL rejeitados na mesma sessão legislativa', 'analogo', J),
    7: ('Noções de Direito Constitucional', 'Direitos e garantias fundamentais', 'Mandado de segurança coletivo', 'analogo', J),
    8: ('Noções de Direito Constitucional', 'Direitos e garantias fundamentais', 'Direitos políticos — incapacidade civil absoluta', 'analogo', J),
    9: ('Noções de Direito Constitucional', 'Direitos e garantias fundamentais', 'Crime inafundável e imprescritível — ação de grupos armados', 'analogo', J),
    12: ('Noções de Direito Administrativo', 'Processo administrativo', 'PAD — entendimento jurisprudencial do STF', 'analogo', J),
    13: ('Noções de Direito Administrativo', 'Processo administrativo', 'Lei 9.784/1999 — decisão coordenada', 'analogo', J),
    14: ('Noções de Direito Administrativo', 'Processo administrativo', 'Lei 9.784/1999 — prioridade de tramitação', 'analogo', J),
    15: ('Noções de Direito Administrativo', 'Controle da administração e improbidade', 'Improbidade culposa — Lei 14.230/2021', 'analogo', J),
    18: ('Noções de Direito Administrativo', 'Licitações e contratos', 'Licitações e contratos — entendimento do STJ', 'analogo', J),
    19: ('Noções de Direito Administrativo', 'Processo administrativo', 'PAD — entendimento do STJ', 'analogo', J),
    20: ('Legislação Especial', 'Lei 14.735/2023 (LONPC)', 'LONPC — competência e organização', 'analogo', J),
    4: ('Noções de Direito Penal', 'Crimes contra a administração pública', 'Corrupção — oferta de vantagem indevida a agente público', 'analogo', J),
    21: ('Noções de Direito Penal', 'Crime e contravenção', 'Teoria da imputação objetiva', 'analogo', J),
    23: ('Noções de Direito Penal', 'Princípios básicos', 'Princípio da insignificância', 'analogo', J),
    26: ('Noções de Direito Penal', 'Crime e contravenção', 'Omissão penalmente relevante', 'analogo', J),
    27: ('Noções de Direito Penal', 'Aplicação da lei penal', 'Territorialidade e extraterritorialidade — crime de genocídio', 'analogo', J),
    31: ('Noções de Direito Processual Penal', 'Aplicação da lei processual e princípios', 'Princípio do juiz natural', 'analogo', J),
    36: ('Noções de Direito Processual Penal', 'Prova', 'Prova testemunhal — quantidade de testemunhas', 'analogo', J),
    39: ('Noções de Direito Processual Penal', 'Inquérito policial', 'Arquivamento de inquérito policial', 'analogo', J),
    41: ('Noções de Direito Penal', 'Racismo (Lei 7.716/1989)', 'Lei 7.716/1989 — atos discriminatórios', 'analogo', J),
    42: ('Noções de Direito Penal', 'ECA (Lei 8.069/1990)', 'Pornografia infantil e ECA', 'analogo', J),
    44: ('Noções de Direito Processual Penal', 'Juizados especiais criminais (Lei 9.099/1995)', 'Transação penal em crimes de trânsito', 'analogo', J),
    45: ('Noções de Direito Processual Penal', 'Juizados especiais criminais (Lei 9.099/1995)', 'Transação penal em ações penais privadas', 'analogo', J),
    46: ('Noções de Direito Penal', 'Lei de Drogas (Lei 11.343/2006)', 'Causa de diminuição de pena — art. 33', 'analogo', J),
    49: ('Noções de Direito Penal', 'Violência doméstica contra criança/adolescente (Lei 14.344/2022)', 'Afastamento do agressor', 'analogo', J),
    95: ('Noções de Direito Penal', 'Crimes ambientais (Lei 9.605/1998)', 'Sanções penais ambientais', 'analogo', J),
    98: ('Noções de Direito Penal', 'Crimes ambientais (Lei 9.605/1998)', 'Circunstância agravante — crime ambiental', 'analogo', J),
}


def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'CEBRASPE\s*[–-]\s*PC/CE DELEGADO\s*[–-]\s*Edital:\s*2025', ' ', s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()


def parse_gab():
    full = '\n'.join(p.get_text() for p in pymupdf.open(GAB))
    toks = [re.sub(r'\s+', '', t) for t in full.splitlines()]
    letters = [t for t in toks if re.fullmatch(r'[A-E]|X', t)]
    # o PDF tem linhas de 1..20 seguidas de 20 letras, etc.; as primeiras 100 letras são o gabarito
    print('gabarito: letras encontradas', len(letters), ''.join(letters[:100]))
    if len(letters) < 100:
        raise ValueError('gabarito incompleto')
    return letters[:100]


def parse_prova():
    full = '\n'.join(p.get_text() for p in pymupdf.open(PROVA))
    ms = list(re.finditer(r'(?im)^\s*Quest[ãa]o\s+(\d{1,3})\s*$', full))
    out = {}
    for i, m in enumerate(ms):
        num = int(m.group(1))
        if num not in CLASS:
            continue
        start = m.end()
        end = ms[i + 1].start() if i + 1 < len(ms) else len(full)
        body = full[start:end]
        pats = {L: re.compile(r'(?m)^[ \t]*' + L + r'[ \t]+(?=\S)') for L in 'ABCDE'}
        a_cands = list(pats['A'].finditer(body))
        chosen = None
        # tentar a partir do fim (evita comandos iniciados por "A ...")
        for am in reversed(a_cands):
            pos = {'A': (am.start(), am.end())}
            cur = am.end()
            ok = True
            for L in 'BCDE':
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
            # fallback: tentar a primeira ocorrência de A que forme sequência
            for am in a_cands:
                pos = {'A': (am.start(), am.end())}
                cur = am.end()
                ok = True
                for L in 'BCDE':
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
            print('SEM OPÇÕES Q', num)
            continue
        comando = clean(body[:chosen['A'][0]])
        opcoes = {}
        for j, L in enumerate('ABCDE'):
            s = chosen[L][1]
            e = chosen['ABCDE'[j + 1]][0] if j < 4 else len(body)
            opcoes[L] = clean(body[s:e])
        out[num] = {'comando': comando, 'opcoes': opcoes}
    return out


def main():
    gab = parse_gab()
    prov = parse_prova()
    result = []
    for num in sorted(CLASS):
        g = gab[num - 1]
        if g == 'X':
            print('PULANDO Q', num, '(anulada)')
            continue
        if num not in prov:
            print('SEM PARSE Q', num)
            continue
        d, assunto, sub, esc, just = CLASS[num]
        q = prov[num]
        ok = bool(q['comando']) and all(q['opcoes'].values()) and len(q['opcoes']) == 5
        result.append({
            'grupo': 1, 'numero': num, 'secao': 'PC-CE 2025 — Delegado',
            'disciplina_pcto': d, 'assunto_pcto': assunto, 'subtopico_pcto': sub,
            'escopo': esc, 'justificativa_classificacao': just,
            'comando': q['comando'], 'opcoes': q['opcoes'], 'gabarito': g, 'parse_ok': ok,
        })
        print(f"Q{num:03d} {g} ok={ok} | {assunto} | {q['comando'][:95]}")
    json.dump(result, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('gerado', OUT, '| questões:', len(result), '| parse_ok:', sum(1 for r in result if r['parse_ok']))


if __name__ == '__main__':
    main()
