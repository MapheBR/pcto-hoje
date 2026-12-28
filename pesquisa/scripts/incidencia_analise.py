# -*- coding: utf-8 -*-
"""Análise de incidência da prova PC-MA 2026 (Oficial Investigador) com classificação
curada por questão para a taxonomia do edital PCTO (Oficial Investigador).
Gera CSVs em pesquisa/dados/ e um resumo em texto.
"""
import csv
import json
import math
from collections import Counter, defaultdict

QS = json.load(open('pesquisa/dados/pcma26_questoes_extraidas.json', encoding='utf-8'))

# Classificação curada: número -> (disciplina_pcto, assunto_pcto, subtopico, escopo, justificativa_curta)
# escopo: "direto" = tópico previsto no item 19.2 do edital PCTO; "analogo" = conteúdo compatível, porém com
# especificidade de outro ente (ex.: lei estadual do MA, Linux); "fora" = não previsto no edital PCTO.
M = {
    1: ('Língua Portuguesa', 'Compreensão e interpretação de textos', 'Ideias do texto', 'direto', ''),
    2: ('Língua Portuguesa', 'Morfossintaxe e pontuação', 'Ponto e vírgula / estrutura argumentativa', 'direto', ''),
    3: ('Língua Portuguesa', 'Coesão textual', 'Referenciação ("Essa visão")', 'direto', ''),
    4: ('Língua Portuguesa', 'Tipos e gêneros textuais', 'Caracterização do texto', 'direto', ''),
    5: ('Língua Portuguesa', 'Semântica e reescrita', 'Substituição lexical', 'direto', ''),
    6: ('Língua Portuguesa', 'Reescrita de frases e parágrafos', 'Correção e preservação de sentido', 'direto', ''),
    7: ('Língua Portuguesa', 'Morfossintaxe e aspectos linguísticos', 'Julgamento de itens', 'direto', ''),
    8: ('Língua Portuguesa', 'Correspondência oficial (MRPR)', 'Reformulação de documento oficial', 'direto', ''),
    9: ('Língua Portuguesa', 'Correspondência oficial (MRPR)', 'Atributos da redação oficial', 'direto', ''),
    10: ('Língua Portuguesa', 'Correspondência oficial (MRPR)', 'Orientações do Manual de Redação', 'direto', ''),
    11: ('Informática', 'Sistemas operacionais (Windows 10/11)', 'Link simbólico em Linux (tópico não citado explicitamente)', 'analogo', 'Linux não consta do item 19.2; compatível com SO'),
    12: ('Informática', 'Windows 10/11', 'Atalhos e arquivos .lnk', 'direto', ''),
    13: ('Informática', 'Redes e Internet (e-mail)', 'Funcionamento de correio eletrônico', 'direto', ''),
    14: ('Informática', 'Redes e Internet (busca)', 'Operadores de pesquisa', 'direto', ''),
    15: ('Informática', 'Redes e Internet (IPv6)', 'Anúncio de roteador/prefixo IPv6', 'direto', ''),
    16: ('Informática', 'Redes e Internet (nuvem)', 'Sincronização e edição colaborativa', 'direto', ''),
    17: ('Informática', 'Segurança da informação / malware', 'Propagação de código malicioso', 'direto', ''),
    18: ('Informática', 'Redes e Internet / segurança', 'Firewalls com estado e alta disponibilidade', 'direto', ''),
    19: ('Informática', 'Preservação de evidências digitais', 'Extração forense e hash', 'direto', ''),
    20: ('Informática', 'Legislação aplicada (LGPD)', 'Controlador e operador de dados', 'direto', ''),
    21: ('Informática', 'Dados e inteligência artificial', 'Aprendizado de máquina supervisionado', 'direto', ''),
    22: ('Informática', 'Criptoativos', 'UTXO e transação Bitcoin', 'direto', ''),
    23: ('Matemática e Raciocínio Lógico', 'Probabilidade', 'Probabilidade em câmeras de segurança', 'direto', ''),
    24: ('Matemática e Raciocínio Lógico', 'Princípios de contagem', 'Código Morse', 'direto', ''),
    25: ('Matemática e Raciocínio Lógico', 'Razões e proporções', 'Análise de boletins por região', 'direto', ''),
    26: ('Matemática e Raciocínio Lógico', 'Problemas geométricos', 'Praça retangular / distância', 'direto', ''),
    27: ('Matemática e Raciocínio Lógico', 'Lógica de primeira ordem', 'Quantificadores', 'direto', ''),
    28: ('Matemática e Raciocínio Lógico', 'Lógica sentencial (proposicional)', 'Relações entre proposições', 'direto', ''),
    29: ('Contabilidade Geral', 'Patrimônio', 'Equação fundamental do patrimônio', 'direto', ''),
    30: ('Contabilidade Geral', 'Atos e fatos administrativos', 'Contrato com efeitos futuros', 'direto', ''),
    31: ('Contabilidade Geral', 'Contas e escrituração', 'Instrumento de registro contábil', 'direto', ''),
    32: ('Contabilidade Geral', 'Contabilização de operações', 'Venda de estoque com recebimento parcelado', 'direto', ''),
    33: ('Contabilidade Geral', 'Balanço patrimonial', 'Ativo circulante', 'direto', ''),
    34: ('Contabilidade Geral', 'Demonstração do resultado do exercício', 'Composição da DRE', 'direto', ''),
    35: ('Estatística', 'Probabilidade', 'Distribuição exponencial / valor esperado', 'direto', ''),
    36: ('Estatística', 'Técnicas de amostragem', 'Amostragem aleatória simples', 'direto', ''),
    37: ('Estatística', 'Probabilidade', 'Distribuição de Poisson / máxima verossimilhança', 'direto', ''),
    38: ('Estatística', 'Técnicas de amostragem', 'Amostragem estratificada (Neyman)', 'direto', ''),
    39: ('Fora do edital PCTO', 'Administração', 'Teoria dos dois fatores (Herzberg)', 'fora', 'Administração/gestão não integra o item 19.2'),
    40: ('Fora do edital PCTO', 'Administração', 'Técnicas orçamentárias', 'fora', 'Orçamento público não integra o item 19.2'),
    41: ('Fora do edital PCTO', 'Administração', 'Sistemas de gestão orçamentária e financeira', 'fora', ''),
    42: ('Fora do edital PCTO', 'Administração', 'Conta Única do Tesouro Nacional', 'fora', ''),
    43: ('Fora do edital PCTO', 'História regional (MA)', 'Balaiada', 'fora', 'História do MA, não do TO'),
    44: ('Fora do edital PCTO', 'Geografia regional (MA)', 'Localização e limites do Maranhão', 'fora', 'Geografia do MA, não do TO'),
    45: ('Fora do edital PCTO', 'Geografia regional (MA)', 'Portos e aeroportos do Maranhão', 'fora', ''),
    46: ('Noções de Direito Penal', 'Crimes contra a pessoa', 'Lesão corporal', 'direto', ''),
    47: ('Noções de Direito Penal', 'Crimes contra a pessoa', 'Abandono de incapaz', 'direto', ''),
    48: ('Noções de Direito Penal', 'Crimes contra a pessoa', 'Crimes contra a honra', 'direto', ''),
    49: ('Noções de Direito Penal', 'Crimes contra a pessoa', 'Crimes contra a liberdade pessoal', 'direto', ''),
    50: ('Noções de Direito Penal', 'Crimes contra o patrimônio', 'Furto', 'direto', ''),
    51: ('Noções de Direito Penal', 'Crimes contra a dignidade sexual', 'Crimes contra a dignidade sexual', 'direto', ''),
    52: ('Noções de Direito Penal', 'Crimes contra o patrimônio', 'Crimes contra o patrimônio', 'direto', ''),
    53: ('Noções de Direito Penal', 'Crimes contra a administração pública', 'Crimes contra a administração pública', 'direto', ''),
    54: ('Noções de Direito Penal', 'Crimes contra a administração pública', 'Crimes contra a administração pública', 'direto', ''),
    55: ('Noções de Direito Penal', 'Teoria do crime / culpabilidade', 'Culpabilidade', 'direto', ''),
    56: ('Noções de Direito Processual Penal', 'Inquérito policial', 'Arquivamento', 'direto', ''),
    57: ('Noções de Direito Processual Penal', 'Aplicação da lei processual e princípios', 'Processo penal brasileiro', 'direto', ''),
    58: ('Noções de Direito Processual Penal', 'Inquérito policial e prova', 'Prova pericial / disposições gerais', 'direto', ''),
    59: ('Noções de Direito Processual Penal', 'Prova', 'Reconhecimento de pessoas', 'direto', ''),
    60: ('Noções de Direito Processual Penal', 'Prisão e liberdade provisória', 'Prisões cautelares e Lei 7.960/1989', 'direto', ''),
    61: ('Noções de Direito Processual Penal', 'Medidas cautelares diversas da prisão', 'Medidas cautelares', 'direto', ''),
    62: ('Noções de Direito Processual Penal', 'Prova', 'Cadeia de custódia', 'direto', ''),
    63: ('Noções de Direito Processual Penal', 'Prisão temporária (Lei 7.960/1989)', 'Requisitos da prisão temporária', 'direto', ''),
    64: ('Fora do edital PCTO', 'Legislação estadual do MA', 'Policiais civis do Maranhão', 'fora', 'Lei estadual do MA não exigida no PCTO'),
    65: ('Legislação Especial', 'Lei 14.735/2023 (LONPC)', 'Exoneração e novo cargo', 'direto', ''),
    66: ('Noções de Direito Administrativo', 'Atos administrativos e poder de polícia', 'Licença para construir', 'direto', ''),
    67: ('Noções de Direito Administrativo', 'Responsabilidade civil do Estado', 'Suicídio de preso provisório', 'direto', ''),
    68: ('Noções de Direito Administrativo', 'Licitações e contratos (Lei 14.133/2021)', 'Diálogo competitivo', 'direto', ''),
    69: ('Noções de Direito Administrativo', 'Poderes da administração', 'Poder disciplinar', 'direto', ''),
    70: ('Fora do edital PCTO', 'Legislação especial federal', 'Lei 4.878/1965 (servidores policiais civis da União)', 'fora', 'Regime federal não aplicável diretamente à PC/TO'),
    71: ('Noções de Direito Administrativo', 'Improbidade administrativa', 'Sanções da Lei 8.429/1992', 'direto', ''),
    72: ('Noções de Direito Constitucional', 'CF/1988 — características', 'Escrita e promulgada', 'direto', ''),
    73: ('Noções de Direito Constitucional', 'Princípios fundamentais', 'Dignidade da pessoa humana', 'direto', ''),
    74: ('Noções de Direito Constitucional', 'Direitos e garantias fundamentais', 'Julgado do STF', 'direto', ''),
    75: ('Noções de Direito Constitucional', 'Direitos e garantias fundamentais', 'Remédios constitucionais', 'direto', ''),
    76: ('Noções de Direito Constitucional', 'Administração pública', 'Acumulação remunerada de cargos', 'direto', ''),
    77: ('Noções de Direito Constitucional', 'Segurança pública', 'Art. 144 da CF/1988', 'direto', ''),
    78: ('Fora do edital PCTO', 'Ordem social', 'Ordem social na CF/1988', 'fora', 'Ordem social não está no rol do item 19.2'),
    79: ('Noções de Direito Constitucional', 'Organização político-administrativa', 'Bens dos estados', 'direto', ''),
    80: ('Noções de Direito Penal', 'Lei de Drogas (Lei 11.343/2006)', 'Posse para consumo pessoal', 'direto', ''),
    81: ('Noções de Direito Penal', 'Violência doméstica (Lei 11.340/2006)', 'Descumprimento de medida protetiva', 'direto', ''),
    82: ('Noções de Direito Penal', 'Estatuto do Desarmamento (Lei 10.826/2003)', 'Posse de munição', 'direto', ''),
    83: ('Noções de Direito Penal', 'Racismo (Lei 7.716/1989)', 'Injúria racial', 'direto', ''),
    84: ('Fora do edital PCTO', 'Lei 9.296/1996', 'Interceptação telefônica', 'fora', 'Lei não listada expressamente no item 19.2 PCTO'),
    85: ('Noções de Direito Penal', 'ECA (Lei 8.069/1990)', 'Infiltração virtual de agentes', 'direto', ''),
    86: ('Noções de Direito Penal', 'Organizações criminosas (Lei 12.850/2013)', 'Ação controlada', 'direto', ''),
    87: ('Noções de Direito Processual Penal', 'Juizados especiais criminais (Lei 9.099/1995)', 'Ritos e infrações de menor potencial ofensivo', 'direto', ''),
    88: ('Direitos Humanos', 'Teoria geral dos direitos humanos', 'Concepção contemporânea', 'direto', ''),
    89: ('Direitos Humanos', 'Sistemas global e interamericano', 'Controle de convencionalidade', 'direto', ''),
    90: ('Direitos Humanos', 'Direitos humanos na CF/1988', 'Tratados e EC 45/2004', 'direto', ''),
    91: ('Direitos Humanos', 'Sistema global de proteção', 'Mecanismos da ONU', 'direto', ''),
    92: ('Direitos Humanos', 'Segurança pública e direitos humanos', 'Princípios Básicos sobre uso da força', 'direto', ''),
    93: ('Fora do edital PCTO', 'Medicina Legal', 'Traumatologia forense', 'fora', 'Medicina Legal não integra o item 19.2'),
    94: ('Fora do edital PCTO', 'Medicina Legal', 'Identificação humana', 'fora', ''),
    95: ('Fora do edital PCTO', 'Medicina Legal', 'Tanatologia', 'fora', ''),
    96: ('Fora do edital PCTO', 'Medicina Legal', 'Toxicologia', 'fora', ''),
    97: ('Fora do edital PCTO', 'Medicina Legal', 'Morte súbita', 'fora', ''),
    98: ('Fora do edital PCTO', 'Criminologia', 'Conceito e métodos', 'fora', 'Criminologia não integra o item 19.2'),
    99: ('Fora do edital PCTO', 'Criminologia', 'Teorias do controle social', 'fora', ''),
    100: ('Fora do edital PCTO', 'Criminologia', 'Teorias sociológicas', 'fora', ''),
}
assert len(M) == 100, len(M)

WEIGHTS_PCTO = {
    'Informática': 17, 'Língua Portuguesa': 10, 'Matemática e Raciocínio Lógico': 10,
    'Contabilidade Geral': 5, 'Direitos Humanos': 5, 'Estatística': 5,
    'Noções de Direito Administrativo': 5, 'Noções de Direito Constitucional': 5,
    'Noções de Direito Penal': 5, 'Noções de Direito Processual Penal': 5,
    'História e Geografia do Tocantins': 4, 'Legislação Especial': 4,
}
assert sum(WEIGHTS_PCTO.values()) == 80

CUSTO = {  # custo relativo de estudo (1-5), julgamento declarado
    'Informática': 5, 'Língua Portuguesa': 4, 'Matemática e Raciocínio Lógico': 4,
    'Contabilidade Geral': 5, 'Direitos Humanos': 3, 'Estatística': 5,
    'Noções de Direito Administrativo': 4, 'Noções de Direito Constitucional': 4,
    'Noções de Direito Penal': 5, 'Noções de Direito Processual Penal': 4,
    'História e Geografia do Tocantins': 3, 'Legislação Especial': 3,
}

# atualizar JSON de questões com a classificação curada
for q in QS:
    d, a, sub, esc, just = M[q['numero']]
    q['disciplina_pcto'] = d
    q['assunto_pcto'] = a
    q['subtopico_pcto'] = sub
    q['escopo'] = esc
    q['justificativa_classificacao'] = just
json.dump(QS, open('pesquisa/dados/pcma26_questoes_classificadas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# reescrever CSV principal com classificação curada
cols = ['id_prova', 'ano', 'banca', 'cargo', 'disciplina', 'topico_edital', 'subtopico', 'id_questao',
        'gabarito', 'formato', 'fonte_url', 'observacoes']
with open('pesquisa/dados/questoes_mapeadas.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for q in QS:
        w.writerow({
            'id_prova': q['prova_id'], 'ano': 2026, 'banca': 'Cebraspe',
            'cargo': 'Oficial Investigador de Polícia (PC/MA)',
            'disciplina': q['secao'], 'topico_edital': q['disciplina_pcto'],
            'subtopico': f"{q['assunto_pcto']} > {q['subtopico_pcto']}" + (f" [{q['escopo']}]" if q['escopo'] != 'direto' else ''),
            'id_questao': q['numero'], 'gabarito': q['gabarito'],
            'formato': 'múltipla escolha A-E (5 opções, uma correta)',
            'fonte_url': 'https://www.cebraspe.org.br/concursos/pc_ma_26_investigador',
            'observacoes': f"grupo {q['grupo']}; seção PC-MA: {q['secao']}; escopo PCTO: {q['escopo']}" + (f"; {q['justificativa_classificacao']}" if q['justificativa_classificacao'] else ''),
        })


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, centre - margin), min(1.0, centre + margin)


# estatísticas: todos os 100 e núcleo em escopo (81)
escopo_counts = Counter(q['escopo'] for q in QS)
in_scope = [q for q in QS if q['escopo'] != 'fora']
n_all, n_in = len(QS), len(in_scope)
disc_all = Counter(q['disciplina_pcto'] for q in QS)
disc_in = Counter(q['disciplina_pcto'] for q in in_scope)
sec_counts = Counter(q['secao'] for q in QS)

rows = []
max_hist = max(disc_in.values()) / n_in
max_peso = max(WEIGHTS_PCTO.values()) / 80
for d in WEIGHTS_PCTO:
    k = disc_in.get(d, 0)
    p = k / n_in
    lo, hi = wilson(k, n_in)
    peso = WEIGHTS_PCTO[d] / 80
    pn = peso / max_peso
    hn = (p / max_hist) if max_hist else 0
    cn = CUSTO[d] / 5
    ip = 0.50 * pn + 0.35 * hn + 0.15 * cn
    rows.append({
        'disciplina': d, 'questoes_pcto_oficial': WEIGHTS_PCTO[d], 'peso_pcto_pct': round(peso * 100, 2),
        'questoes_pcma_escopo': k, 'inc_pcma_pct': round(p * 100, 2),
        'ic95_inf_pct': round(lo * 100, 2), 'ic95_sup_pct': round(hi * 100, 2),
        'custo_relativo_1a5': CUSTO[d], 'peso_norm': round(pn, 4), 'inc_norm': round(hn, 4),
        'custo_norm': round(cn, 4), 'IP_preliminar': round(ip, 4),
    })
rows.sort(key=lambda r: (-r['IP_preliminar'], -r['peso_pcto_pct'], r['disciplina']))
for i, r in enumerate(rows, 1):
    r['ranking_IP'] = i
    r['faixa'] = 'P1' if i <= 4 else ('P2' if i <= 8 else 'P3')

with open('pesquisa/dados/incidencia_por_disciplina.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

# tópicos (assunto) dentro do escopo
top_counts = Counter((q['disciplina_pcto'], q['assunto_pcto']) for q in in_scope)
top_rows = []
for (d, a), k in sorted(top_counts.items(), key=lambda kv: (-kv[1], kv[0][0], kv[0][1])):
    n_d = disc_in[d]
    lo, hi = wilson(k, n_d)
    top_rows.append({'disciplina': d, 'assunto': a, 'n': k, 'n_disciplina': n_d,
                     'pct_dentro_disciplina': round(100 * k / n_d, 1),
                     'ic95_inf_pct': round(lo * 100, 1), 'ic95_sup_pct': round(hi * 100, 1)})
with open('pesquisa/dados/incidencia_por_assunto.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(top_rows[0].keys()))
    w.writeheader()
    w.writerows(top_rows)

summary = {
    'fonte': 'PC-MA 2026 Oficial Investigador (Cebraspe, aplicação 06/12/2026; gabaritos preliminares oficiais)',
    'n_total': n_all, 'n_escopo': n_in, 'escopo': dict(escopo_counts),
    'secoes_pcma': dict(sec_counts), 'disciplinas_pcma_escopo': dict(disc_in),
    'ranking': rows, 'topicos': top_rows,
}
json.dump(summary, open('pesquisa/dados/incidencia_resumo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('N total', n_all, '| em escopo', n_in, '| escopo', dict(escopo_counts))
print('\nRANKING IP:')
for r in rows:
    print(f"{r['ranking_IP']:2d} {r['faixa']} {r['disciplina']:38s} peso {r['questoes_pcto_oficial']:2d} ({r['peso_pcto_pct']:5.2f}%) | PC-MA {r['questoes_pcma_escopo']:2d} ({r['inc_pcma_pct']:5.2f}%, IC95 {r['ic95_inf_pct']:4.1f}-{r['ic95_sup_pct']:4.1f}) | IP {r['IP_preliminar']:.3f}")
print('\nTÓPICOS (n>=2):')
for t in top_rows:
    if t['n'] >= 2:
        print(f"  {t['disciplina']} > {t['assunto']}: {t['n']}/{t['n_disciplina']} ({t['pct_dentro_disciplina']}%)")
