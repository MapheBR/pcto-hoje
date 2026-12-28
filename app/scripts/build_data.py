# -*- coding: utf-8 -*-
"""Gera os dados estáticos do aplicativo PCTO a partir da pesquisa consolidada.
Saídas em app/data/: trilha.json, questoes.json, plano.json, redacao_temas.json, avisos.json.
"""
import csv
import json
import math
import os
import re
from collections import defaultdict
from datetime import date, timedelta

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PESQ = os.path.join(ROOT, 'pesquisa')
OUT = os.path.join(ROOT, 'app', 'data')
os.makedirs(OUT, exist_ok=True)

EDITAL_URL = 'https://cdn.cebraspe.org.br/concursos/pc_to_26_oficial/arquivos/9AA639E159051A4D037572AAB72400EC68C7C5BBDA6A371FFE7E92A2FFC723B6.pdf'
CEBRASPE_PCMA = 'https://www.cebraspe.org.br/concursos/pc_ma_26_investigador'
PLANALTO = 'https://www.planalto.gov.br/ccivil_03/'
CF = PLANALTO + 'constituicao/constituicao.htm'
CP = PLANALTO + 'decreto-lei/del2848compilado.htm'
CPP = PLANALTO + 'decreto-lei/del3689compilado.htm'
LONPC = PLANALTO + '_ato2023-2026/2023/lei/l14735.htm'
LEI4653 = 'https://www.al.to.leg.br/arquivos/lei_4653-2025_74383.PDF'
LEI3461 = 'https://www.al.to.leg.br/arquivos/lei_3461-2019_62254.PDF'
ALETO = 'https://www.al.to.leg.br/'
GOVERNO_TO = 'https://www.to.gov.br/'

LAWS = {
    'racismo': PLANALTO + 'leis/l7716.htm',
    'temporaria': PLANALTO + 'leis/l7960.htm',
    'eca': PLANALTO + 'leis/l8069.htm',
    'hediondos': PLANALTO + 'leis/l8072.htm',
    'improbidade': PLANALTO + 'leis/l8429.htm',
    'jecrim': PLANALTO + 'leis/l9099.htm',
    'tortura': PLANALTO + 'leis/l9455.htm',
    'ctb': PLANALTO + 'leis/l9503compilado.htm',
    'ambiental': PLANALTO + 'leis/l9605.htm',
    'proc_adm': PLANALTO + 'leis/l9784.htm',
    'desarmamento': PLANALTO + 'leis/2003/l10.826.htm',
    'maria_penha': PLANALTO + '_ato2004-2006/2006/lei/l11340.htm',
    'drogas': PLANALTO + '_ato2004-2006/2006/lei/l11343.htm',
    'delitos_info': PLANALTO + '_ato2011-2014/2012/lei/l12737.htm',
    'investigacao': PLANALTO + '_ato2011-2014/2013/lei/l12830.htm',
    'org_crim': PLANALTO + '_ato2011-2014/2013/lei/l12850.htm',
    'juventude': PLANALTO + '_ato2011-2014/2013/lei/l12852.htm',
    'marco_civil': PLANALTO + '_ato2011-2014/2014/lei/l12965.htm',
    'lgpd': PLANALTO + '_ato2015-2018/2018/lei/l13709.htm',
    'abuso': PLANALTO + '_ato2019-2022/2019/lei/l13869.htm',
    'licitacoes': PLANALTO + '_ato2019-2022/2021/lei/l14133.htm',
    'violencia_crianca': PLANALTO + '_ato2019-2022/2022/lei/l14344.htm',
    'decreto_marco': PLANALTO + '_ato2015-2018/2016/decreto/d8771.htm',
    'budapeste': PLANALTO + '_ato2023-2026/2023/decreto/d11491.htm',
    'pndh3': PLANALTO + '_ato2007-2010/2009/decreto/d7037.htm',
}


def T(id_, assunto, subtopicos, prof=2, url=None, fonte='Edital, item 19.2 (pp. 60–63)'):
    return {'id': id_, 'assunto': assunto, 'subtopicos': subtopicos, 'profundidade': prof,
            'url': url or EDITAL_URL, 'fonte': fonte}


DISCIPLINAS = {
    'Informática': {
        'peso': 17, 'prioridade': 'P1', 'icone': 'laptop', 'cor': '#2563eb', 'ordem': 1,
        'descricao': 'Maior peso da prova (17 questões). Windows/Office, redes, segurança, evidências digitais, OSINT, IA, criptoativos e legislação aplicada.',
        'topicos': [
            T('info-1', 'Windows 10/11', 'Fundamentos, pastas e arquivos, permissões, atalhos, configurações', 3, CEBRASPE_PCMA),
            T('info-2', 'Microsoft 365 (Word, Excel, PowerPoint)', 'Interface, formatação, estilos, fórmulas e funções, gráficos, apresentações', 3, CEBRASPE_PCMA),
            T('info-3', 'Redes e Internet — conceitos', 'Tipos de rede, protocolos, nuvem, navegadores, redes sociais, deep/dark web, e-mail, busca, segurança, backup', 3, CEBRASPE_PCMA),
            T('info-4', 'Redes/Internet aplicadas à investigação', 'IPv4/IPv6, NAT/CGNAT, DNS, HTTP/HTTPS, SMTP/IMAP, VPN/proxy/Tor, registros de conexão, cabeçalho de e-mail', 3, CEBRASPE_PCMA),
            T('info-5', 'Segurança da informação', 'CIA, MFA, certificação/assinatura digital, criptografia simétrica/assimétrica/hash, malware', 3, CEBRASPE_PCMA),
            T('info-6', 'Crimes cibernéticos e fraudes', 'Engenharia social, phishing, invasão, SIM swap, fraudes em meios de pagamento, deepfake', 2, CEBRASPE_PCMA),
            T('info-7', 'Preservação de evidências digitais', 'Metadados, isolamento, hash, cadeia de custódia', 3, CPP),
            T('info-8', 'Dispositivos móveis', 'IMEI, SIM/eSIM, ERB, geolocalização, apps de mensagem, backup', 2, CEBRASPE_PCMA),
            T('info-9', 'OSINT', 'Operadores de busca, redes sociais, verificação de imagens, preservação', 2, CEBRASPE_PCMA),
            T('info-10', 'Dados e inteligência artificial', 'Dados estruturados/não estruturados, bancos de dados, análise de vínculos, IA generativa, riscos', 2, CEBRASPE_PCMA),
            T('info-11', 'Criptoativos', 'Blockchain, carteiras, chaves, rastreabilidade, exchanges', 2, 'https://www.bcb.gov.br/'),
            T('info-12', 'Legislação aplicada', 'Marco Civil (12.965/2014 e Decreto 8.771/2016); LGPD (13.709/2018); Lei 12.737/2012; Convenção de Budapeste (Decreto 11.491/2023)', 3, LAWS['lgpd']),
        ],
        'materiais': [
            ('Edital oficial PCTO (PDF)', EDITAL_URL),
            ('Marco Civil da Internet (Lei 12.965/2014)', LAWS['marco_civil']),
            ('LGPD (Lei 13.709/2018)', LAWS['lgpd']),
            ('Lei 12.737/2012 — delitos informáticos', LAWS['delitos_info']),
            ('Decreto 8.771/2016 — regulamento do Marco Civil', LAWS['decreto_marco']),
            ('Decreto 11.491/2023 — Convenção de Budapeste', LAWS['budapeste']),
            ('Prova PC-MA 2026 (Oficial Investigador) — questões A–E', CEBRASPE_PCMA),
        ],
    },
    'Língua Portuguesa': {
        'peso': 10, 'prioridade': 'P1', 'icone': 'book', 'cor': '#0f766e', 'ordem': 2,
        'descricao': '10 questões (12,5%) + base para a redação. Interpretação, coesão, morfossintaxe, reescrita e correspondência oficial.',
        'topicos': [
            T('lp-1', 'Compreensão e interpretação de textos', 'Ideia principal, inferências, paráfrase, argumentação, coesão global', 3),
            T('lp-2', 'Tipos e gêneros textuais', 'Dissertativo, narrativo, descritivo, injuntivo; gêneros oficiais', 2),
            T('lp-3', 'Ortografia oficial', 'Acordo ortográfico, acentuação, hífen, grafia', 2, CEBRASPE_PCMA),
            T('lp-4', 'Coesão textual', 'Referenciação, substituição, repetição, conectores, sequenciação; tempos e modos verbais', 3),
            T('lp-5', 'Morfossintaxe', 'Classes de palavras, coordenação, subordinação, pontuação, concordância, regência, crase, colocação pronominal', 3),
            T('lp-6', 'Reescrita de frases e parágrafos', 'Significação, substituição, reorganização, gêneros e formalidade', 3),
            T('lp-7', 'Correspondência oficial', 'Manual de Redação da Presidência da República: tipos, estrutura, atributos, pronomes de tratamento, fecho, formalidade', 3, CEBRASPE_PCMA),
        ],
        'materiais': [
            ('Edital oficial PCTO (PDF)', EDITAL_URL),
            ('Prova PC-MA 2026 — Língua Portuguesa (questões A–E)', CEBRASPE_PCMA),
            ('Edital PCTO — prova discursiva (item 9)', EDITAL_URL),
        ],
    },
    'Matemática e Raciocínio Lógico': {
        'peso': 10, 'prioridade': 'P1', 'icone': 'calculator', 'cor': '#7c3aed', 'ordem': 3,
        'descricao': '10 questões (12,5%). Base matemática, proporções, contagem, probabilidade e lógica proposicional/de primeira ordem.',
        'topicos': [
            T('mrl-1', 'Conjuntos numéricos', 'Naturais, inteiros, racionais, reais; operações; intervalos', 2),
            T('mrl-2', 'Sistema legal de medidas', 'Comprimento, massa, tempo, área, volume', 1),
            T('mrl-3', 'Razões e proporções', 'Divisão proporcional, regra de três simples e composta, porcentagens', 3),
            T('mrl-4', 'Equações e inequações de 1º e 2º graus', 'Resolução, sistemas, problemas', 3),
            T('mrl-5', 'Sistemas lineares', 'Escalonamento, discussão, aplicações', 2),
            T('mrl-6', 'Funções e gráficos', 'Domínio, imagem, função afim, quadrática, leitura de gráficos', 2),
            T('mrl-7', 'Princípios de contagem', 'PFC, permutações, combinações, arranjos', 3),
            T('mrl-8', 'Progressões aritméticas e geométricas', 'Termo geral, soma', 2),
            T('mrl-9', 'Compreensão de estruturas lógicas', 'Proposições, raciocínio lógico, argumentos', 3),
            T('mrl-10', 'Lógica de argumentação', 'Analogias, inferências, deduções, conclusões, validade', 3),
            T('mrl-11', 'Lógica sentencial (proposicional)', 'Proposições simples/compostas, tabelas-verdade, equivalências, De Morgan, diagramas lógicos', 3),
            T('mrl-12', 'Lógica de primeira ordem', 'Quantificadores, predicados, tradução', 3),
            T('mrl-13', 'Contagem e probabilidade', 'Probabilidade em problemas de contagem', 3),
            T('mrl-14', 'Operações com conjuntos', 'União, interseção, diferença, diagramas de Venn', 2),
            T('mrl-15', 'Problemas aritméticos, geométricos e matriciais', 'Proporção, geometria plana, matrizes/determinantes', 3),
        ],
        'materiais': [
            ('Edital oficial PCTO (PDF)', EDITAL_URL),
            ('Prova PC-MA 2026 — Raciocínio Lógico (questões A–E)', CEBRASPE_PCMA),
        ],
    },
    'Noções de Direito Penal': {
        'peso': 5, 'prioridade': 'P1', 'icone': 'scale', 'cor': '#b91c1c', 'ordem': 4,
        'descricao': '5 questões nominais, mas 20 blocos de leis penais especiais. Alta incidência na prova análoga (16 questões em escopo).',
        'topicos': [
            T('pen-1', 'Princípios básicos', 'Legalidade, anterioridade, intervenção mínima, fragmentariedade, culpabilidade', 3, CP),
            T('pen-2', 'Crime e contravenção', 'Crime, contravenção, iter criminis, consumado/tentado, desistência, arrependimento, concurso de pessoas', 3, CP),
            T('pen-3', 'Aplicação da lei penal', 'Territorialidade, extraterritorialidade, lei excepcional/temporária, contagem de prazo, irretroatividade, conflito de leis', 3, CP),
            T('pen-4', 'Crimes contra a pessoa', 'Homicídio, lesão corporal, abandono de incapaz, honra, liberdade pessoal, ameaça', 3, CP),
            T('pen-5', 'Crimes contra o patrimônio', 'Furto, roubo, extorsão, estelionato, receptação, dano', 3, CP),
            T('pen-6', 'Crimes contra a dignidade sexual', 'Estupro, importunação, assédio, violação mediante fraude, exploração', 3, CP),
            T('pen-7', 'Crimes contra a administração pública', 'Peculato, corrupção, prevaricação, resistência, desobediência', 3, CP),
            T('pen-8', 'Crimes hediondos (Lei 8.072/1990)', 'Rol, tráfico privilegiado, progressão, prisão temporária', 2, LAWS['hediondos']),
            T('pen-9', 'Racismo (Lei 7.716/1989)', 'Crimes de preconceito, injúria racial (Lei 14.532/2023), ação penal', 3, LAWS['racismo']),
            T('pen-10', 'Abuso de autoridade (Lei 13.869/2019)', 'Sujeitos, condutas, efeitos, sanções', 2, LAWS['abuso']),
            T('pen-11', 'Tortura (Lei 9.455/1997)', 'Crime, sujeitos, penas, efeitos', 2, LAWS['tortura']),
            T('pen-12', 'ECA (Lei 8.069/1990)', 'Proteção integral, atos infracionais, crimes, infiltração virtual', 3, LAWS['eca']),
            T('pen-13', 'Organizações criminosas (Lei 12.850/2013)', 'Conceito, colaboração premiada, ação controlada, infiltração', 3, LAWS['org_crim']),
            T('pen-14', 'Crimes de trânsito (Lei 9.503/1997)', 'Crimes do CTB, embriaguez, racha, homicídio culposo na direção', 2, LAWS['ctb']),
            T('pen-15', 'Violência doméstica contra a mulher (Lei 11.340/2006)', 'Medidas protetivas, crimes, descumprimento, ação penal', 3, LAWS['maria_penha']),
            T('pen-16', 'Lei de drogas (Lei 11.343/2006)', 'Tráfico, posse para consumo, lavagem, associação, causas de aumento', 3, LAWS['drogas']),
            T('pen-17', 'Violência doméstica contra criança/adolescente (Lei 14.344/2022)', 'Conceito, medidas protetivas, crimes, agravantes', 2, LAWS['violencia_crianca']),
            T('pen-18', 'Crimes ambientais (Lei 9.605/1998)', 'Crimes contra fauna/flora, poluição, responsabilidade', 2, LAWS['ambiental']),
            T('pen-19', 'Estatuto do Desarmamento (Lei 10.826/2003)', 'Posse, porte, comércio, munição, causas de aumento', 3, LAWS['desarmamento']),
            T('pen-20', 'Estatuto da Juventude (Lei 12.852/2013)', 'Direitos, políticas, conselhos', 1, LAWS['juventude']),
            T('pen-21', 'Disposições constitucionais aplicáveis', 'Direitos fundamentais na lei penal', 2, CF),
        ],
        'materiais': [
            ('Código Penal (Decreto-Lei 2.848/1940)', CP),
            ('Lei 7.716/1989 — racismo', LAWS['racismo']),
            ('Lei 8.072/1990 — crimes hediondos', LAWS['hediondos']),
            ('Lei 13.869/2019 — abuso de autoridade', LAWS['abuso']),
            ('Lei 9.455/1997 — tortura', LAWS['tortura']),
            ('Lei 8.069/1990 — ECA', LAWS['eca']),
            ('Lei 12.850/2013 — organizações criminosas', LAWS['org_crim']),
            ('Lei 9.503/1997 — CTB', LAWS['ctb']),
            ('Lei 11.340/2006 — Maria da Penha', LAWS['maria_penha']),
            ('Lei 11.343/2006 — drogas', LAWS['drogas']),
            ('Lei 14.344/2022 — violência contra criança/adolescente', LAWS['violencia_crianca']),
            ('Lei 9.605/1998 — crimes ambientais', LAWS['ambiental']),
            ('Lei 10.826/2003 — Estatuto do Desarmamento', LAWS['desarmamento']),
            ('Lei 12.852/2013 — Estatuto da Juventude', LAWS['juventude']),
            ('Prova PC-MA 2026 — Direito Penal e leis especiais', CEBRASPE_PCMA),
        ],
    },
    'Noções de Direito Processual Penal': {
        'peso': 5, 'prioridade': 'P2', 'icone': 'file-text', 'cor': '#9a3412', 'ordem': 5,
        'descricao': '5 questões (6,25%). Inquérito, prova, prisões e cautelares, JECRIM e investigação criminal.',
        'topicos': [
            T('cpp-1', 'Aplicação da lei processual', 'Tempo, espaço, pessoas; princípios; lei processual no tempo', 3, CPP),
            T('cpp-2', 'Inquérito policial', 'Conceito, características, instauração, diligências, indiciamento, encerramento, arquivamento', 3, CPP),
            T('cpp-3', 'Prova', 'Corpo de delito/perícias, interrogatório, confissão, testemunhas, reconhecimento, acareação, documentos, indícios, busca e apreensão, cadeia de custódia', 3, CPP),
            T('cpp-4', 'Prisão e liberdade provisória', 'Prisão em flagrante, preventiva, temporária, liberdade provisória, fiança', 3, CPP),
            T('cpp-5', 'Medidas cautelares diversas da prisão', 'Art. 319 e ss., proporcionalidade, revogação', 3, CPP),
            T('cpp-6', 'Prisão temporária (Lei 7.960/1989)', 'Cabimento, prazo, renovação, direitos', 3, LAWS['temporaria']),
            T('cpp-7', 'Juizados especiais criminais (Lei 9.099/1995)', 'Infrações de menor potencial ofensivo, TCO, transação, suspensão condicional', 2, LAWS['jecrim']),
            T('cpp-8', 'Investigação criminal (Lei 12.830/2013)', 'Delegado de polícia, atribuições, indiciamento, relatório', 2, LAWS['investigacao']),
            T('cpp-9', 'Disposições constitucionais aplicáveis', 'Devido processo legal, contraditório, ampla defesa, presunção de inocência', 2, CF),
        ],
        'materiais': [
            ('Código de Processo Penal (Decreto-Lei 3.689/1941)', CPP),
            ('Lei 7.960/1989 — prisão temporária', LAWS['temporaria']),
            ('Lei 9.099/1995 — Juizados Especiais', LAWS['jecrim']),
            ('Lei 12.830/2013 — investigação criminal', LAWS['investigacao']),
            ('Prova PC-MA 2026 — Processo Penal', CEBRASPE_PCMA),
        ],
    },
    'Contabilidade Geral': {
        'peso': 5, 'prioridade': 'P2', 'icone': 'bar-chart', 'cor': '#0369a1', 'ordem': 6,
        'descricao': '5 questões (6,25%). Base contábil: patrimônio, fatos, contas, escrituração, BP, DRE e NBCs.',
        'topicos': [
            T('cont-1', 'Conceitos, objetivos e finalidades da contabilidade', 'Usuários, informações contábeis, campo de atuação, objeto', 2, 'https://cfc.org.br/'),
            T('cont-2', 'Patrimônio', 'Bens, direitos, obrigações, patrimônio líquido, equação fundamental', 3),
            T('cont-3', 'Atos e fatos administrativos', 'Atos vs. fatos; permutativos, modificativos, mistos', 3),
            T('cont-4', 'Contas', 'Débito/crédito, naturezas, classificação', 2),
            T('cont-5', 'Plano de contas', 'Estrutura, níveis, contas sintéticas/analíticas', 2),
            T('cont-6', 'Escrituração', 'Livros contábeis, partidas dobradas, instrumentos de registro', 2),
            T('cont-7', 'Contabilização de operações diversas', 'Compras, vendas, estoques, provisões, despesas/receitas, baixas', 3),
            T('cont-8', 'Balancete', 'Balancete de verificação, tipos, finalidades', 2),
            T('cont-9', 'Balanço patrimonial', 'Ativo, passivo, PL, circulante/não circulante, grupamentos', 3),
            T('cont-10', 'Demonstração do resultado do exercício (DRE)', 'Receitas, despesas, resultados, estrutura', 3),
            T('cont-11', 'Normas Brasileiras de Contabilidade', 'Estrutura das NBCs, CPC, convergência internacional', 1, 'https://cfc.org.br/'),
        ],
        'materiais': [
            ('Edital oficial PCTO (PDF)', EDITAL_URL),
            ('Conselho Federal de Contabilidade (CFC)', 'https://cfc.org.br/'),
            ('Prova PC-MA 2026 — Contabilidade (questões A–E)', CEBRASPE_PCMA),
        ],
    },
    'Noções de Direito Constitucional': {
        'peso': 5, 'prioridade': 'P2', 'icone': 'landmark', 'cor': '#1d4ed8', 'ordem': 7,
        'descricao': '5 questões (6,25%). CF/1988, direitos e garantias, administração pública, Poderes, segurança pública.',
        'topicos': [
            T('const-1', 'CF/1988: princípios fundamentais e poderes constituintes', 'Conceito, classificação, princípios (art. 1º–4º), poder constituinte originário/derivado/decorrente', 3, CF),
            T('const-2', 'Aplicabilidade das normas constitucionais', 'Eficácia plena, contida, limitada; normas programáticas', 2, CF),
            T('const-3', 'Direitos e garantias fundamentais', 'Direitos individuais/coletivos, sociais, remédios constitucionais, deveres', 3, CF),
            T('const-4', 'Organização político-administrativa', 'Estado federal, União, estados, DF, municípios, territórios; bens', 2, CF),
            T('const-5', 'Administração pública', 'Disposições gerais, servidores, acumulação, teto, improbidade', 3, CF),
            T('const-6', 'Poder Executivo', 'Atribuições, responsabilidade, Ministros', 2, CF),
            T('const-7', 'Poder Legislativo', 'Estrutura, imunidades, processo legislativo, CPI', 2, CF),
            T('const-8', 'Poder Judiciário', 'Organização, garantias, competências, Súmula Vinculante', 2, CF),
            T('const-9', 'Funções essenciais à justiça', 'MP, advocacia pública, Defensoria Pública', 2, CF),
            T('const-10', 'Defesa do Estado e das instituições democráticas', 'Estado de defesa, estado de sítio, segurança pública (art. 144 e 144-A, com a EC 142/2026) e Susp', 3, CF),
        ],
        'materiais': [
            ('Constituição Federal de 1988', CF),
            ('Prova PC-MA 2026 — Direito Constitucional', CEBRASPE_PCMA),
        ],
    },
    'Estatística': {
        'peso': 5, 'prioridade': 'P2', 'icone': 'trending-up', 'cor': '#047857', 'ordem': 8,
        'descricao': '5 questões (6,25%). Estatística descritiva, probabilidade e técnicas de amostragem.',
        'topicos': [
            T('est-1', 'Estatística descritiva / análise exploratória', 'População/amostra, variáveis, tabelas/gráficos, medidas de posição, dispersão, assimetria, curtose', 2),
            T('est-2', 'Probabilidade', 'Experimento aleatório, espaço amostral, eventos, axiomas, probabilidade condicional, independência, variáveis aleatórias, distribuições usuais', 3),
            T('est-3', 'Técnicas de amostragem', 'Aleatória simples, estratificada, sistemática, conglomerados, tamanho amostral, estimadores', 3),
        ],
        'materiais': [
            ('Edital oficial PCTO (PDF)', EDITAL_URL),
            ('Prova PC-MA 2026 — Estatística (questões A–E)', CEBRASPE_PCMA),
        ],
    },
    'Noções de Direito Administrativo': {
        'peso': 5, 'prioridade': 'P3', 'icone': 'folder', 'cor': '#6d28d9', 'ordem': 9,
        'descricao': '5 questões (6,25%). Atos, poderes, responsabilidade civil, licitações, improbidade e processo administrativo.',
        'topicos': [
            T('adm-1', 'Estado, governo e administração pública', 'Conceitos, elementos, formas de Estado/governo, administração direta/indireta', 2),
            T('adm-2', 'Direito administrativo', 'Conceito, fontes, codificação, autonomia', 1),
            T('adm-3', 'Ato administrativo', 'Conceito, requisitos, atributos, modalidades, inexistência, anulação, revogação, convalidação', 3),
            T('adm-4', 'Poderes da administração', 'Hierárquico, disciplinar, regulamentar, de polícia; uso e abuso do poder', 3),
            T('adm-5', 'Regime jurídico-administrativo', 'Conceito, princípios expressos e implícitos', 2),
            T('adm-6', 'Responsabilidade civil do Estado', 'Teoria objetiva, risco administrativo, excludentes, ação regressiva', 3),
            T('adm-7', 'Serviços públicos', 'Conceito, classificação, concessão/permissão', 2),
            T('adm-8', 'Organização administrativa', 'Centralização/descentralização, concentração/desconcentração, administração direta/indireta', 2),
            T('adm-9', 'Controle da administração e improbidade', 'Controle administrativo, judicial e legislativo; improbidade administrativa (Lei 8.429/1992)', 3, LAWS['improbidade']),
            T('adm-10', 'Processo administrativo', 'Lei 9.784/1999: princípios, fases, prazos, recursos; legislação estadual aplicável', 2, LAWS['proc_adm']),
            T('adm-11', 'Licitações e contratos', 'Lei 14.133/2021: modalidades, diálogo competitivo, contratos, fiscalização', 3, LAWS['licitacoes']),
            T('adm-12', 'Agente público', 'Legislação pertinente, disposições constitucionais, cargo/emprego/função', 2, CF),
            T('adm-13', 'Cargo, emprego e função pública', 'Provimento, posse, exercício, exoneração, aposentadoria, acumulação', 2),
        ],
        'materiais': [
            ('Lei 8.429/1992 — improbidade administrativa', LAWS['improbidade']),
            ('Lei 9.784/1999 — processo administrativo federal', LAWS['proc_adm']),
            ('Lei 14.133/2021 — licitações e contratos', LAWS['licitacoes']),
            ('Prova PC-MA 2026 — Direito Administrativo', CEBRASPE_PCMA),
        ],
    },
    'Direitos Humanos': {
        'peso': 5, 'prioridade': 'P3', 'icone': 'heart-handshake', 'cor': '#be123c', 'ordem': 10,
        'descricao': '5 questões (6,25%). Teoria geral, sistemas de proteção, DH na CF, grupos vulneráveis e uso da força.',
        'topicos': [
            T('dh-1', 'Teoria geral dos direitos humanos', 'Conceito, fundamentos, dimensões, universalismo × relativismo, características', 2),
            T('dh-2', 'Sistemas global e interamericano; tratados; DH na CF', 'ONU, Pacto de San José, Corte IDH, controle de convencionalidade, art. 5º §3º/§4º, EC 45/2004', 3, CF),
            T('dh-3', 'Democracia, cidadania e DH', 'Estado democrático de direito, participação, cidadania', 1),
            T('dh-4', 'Grupos vulneráveis', 'Mulheres, idosos, crianças/adolescentes, povos indígenas e comunidades tradicionais, PcD, LGBTQIA+, refugiados', 2, 'https://www.gov.br/mdh/pt-br'),
            T('dh-5', 'Segurança pública e DH', 'Dignidade, uso proporcional da força, prevenção à tortura, direitos da pessoa presa, atuação policial', 3),
            T('dh-6', 'Política Nacional de DH, educação em DH e cultura de proteção', 'PNDH-3, educação em DH, cultura de paz/direitos', 1, LAWS['pndh3']),
        ],
        'materiais': [
            ('Constituição Federal de 1988', CF),
            ('Decreto 7.037/2009 — PNDH-3', LAWS['pndh3']),
            ('Ministério dos Direitos Humanos e da Cidadania', 'https://www.gov.br/mdh/pt-br'),
            ('Prova PC-MA 2026 — Direitos Humanos', CEBRASPE_PCMA),
        ],
    },
    'Legislação Especial': {
        'peso': 4, 'prioridade': 'P3', 'icone': 'scroll', 'cor': '#854d0e', 'ordem': 11,
        'descricao': '4 questões (5,0%). Estatuto dos Servidores da PC/TO (3.461/2019), LONPC (14.735/2023) e Lei 4.653/2025.',
        'topicos': [
            T('leg-1', 'Lei Estadual 3.461/2019 - Estatuto dos Servidores da Polícia Civil do TO', 'Organização, cargos/carreiras, direitos, deveres, regime disciplinar, provimento, vacância', 3, LEI3461, 'Edital, item 19.2; ALETO (PDF verificado em 28/12/2026)'),
            T('leg-2', 'Lei Federal 14.735/2023 — LONPC', 'Princípios, organização das polícias civis, carreiras, atribuições, corregedoria, formação', 3, LONPC),
            T('leg-3', 'Lei Estadual 4.653/2025 — adaptação à LONPC', 'Extinção de agente e escrivão; aproveitamento como Oficial Investigador; quadro permanente, subsídios e regras de transição', 3, LEI4653),
        ],
        'materiais': [
            ('Lei 14.735/2023 — Lei Orgânica Nacional das Polícias Civis', LONPC),
            ('Lei Estadual 4.653/2025 (PDF ALETO)', LEI4653),
            ('Lei Estadual 3.461/2019 - Estatuto dos Servidores da PC/TO (PDF ALETO)', LEI3461),
            ('Prova PC-MA 2026 — questão de LONPC', CEBRASPE_PCMA),
        ],
    },
    'História e Geografia do Tocantins': {
        'peso': 4, 'prioridade': 'P3', 'icone': 'map', 'cor': '#166534', 'ordem': 12,
        'descricao': '4 questões (5,0%). Formação histórica, território, natureza, população, economia e atualidades do TO.',
        'topicos': [
            T('hg-1', 'Movimento separatista', 'Antecedentes, elite regional, economia, relação com Goiás', 2, GOVERNO_TO),
            T('hg-2', 'Criação do Estado', 'Constituição de 1988, ADCT, instalação em 1989', 2, GOVERNO_TO),
            T('hg-3', 'Organização política e territorial', 'Divisão política, regiões administrativas, municípios, mesorregiões/microrregiões', 2, GOVERNO_TO),
            T('hg-4', 'Patrimônio histórico e cultural', 'Bens materiais/imateriais, centros históricos, festas, cultura', 1, 'https://www.gov.br/iphan/pt-br'),
            T('hg-5', 'Símbolos', 'Bandeira, brasão, hino', 1, GOVERNO_TO),
            T('hg-6', 'Clima, vegetação, hidrografia, relevo', 'Bioma Cerrado, clima tropical, bacia Araguaia-Tocantins, relevo, solos', 2, GOVERNO_TO),
            T('hg-7', 'Dinâmica populacional', 'Migração, crescimento, estrutura etária, urbanização', 2, GOVERNO_TO),
            T('hg-8', 'Povos indígenas e comunidades quilombolas', 'Terras indígenas, povos, quilombos, direitos', 2, GOVERNO_TO),
            T('hg-9', 'Matriz produtiva', 'Extrativismo, agropecuária empresarial, indústria, comércio', 2, GOVERNO_TO),
            T('hg-10', 'Matriz energética', 'Hidrelétricas, PCHs, solar/eólica, transmissão', 2, GOVERNO_TO),
            T('hg-11', 'Questão ambiental', 'Desmatamento, queimadas, recursos hídricos, conflitos', 2, 'https://naturatins.to.gov.br/'),
            T('hg-12', 'Unidades de conservação', 'Parques estaduais/nacionais, APA, Jalapão, Cantão', 2, 'https://naturatins.to.gov.br/'),
            T('hg-13', 'Atualidades (economia, política e desenvolvimento)', 'Notícias do TO, obras, indicadores, políticas públicas', 2, GOVERNO_TO),
        ],
        'materiais': [
            ('Governo do Tocantins', GOVERNO_TO),
            ('Instituto Natureza do Tocantins (Naturatins)', 'https://naturatins.to.gov.br/'),
            ('IPHAN', 'https://www.gov.br/iphan/pt-br'),
            ('ALETO', ALETO),
        ],
    },
}

for nome, d in DISCIPLINAS.items():
    d['nome'] = nome

# ---------------- questões ----------------
qs_pcma = json.load(open(os.path.join(PESQ, 'dados', 'pcma26_questoes_classificadas.json'), encoding='utf-8'))
qs_cbmto = json.load(open(os.path.join(PESQ, 'dados', 'cbmto22_questoes_classificadas.json'), encoding='utf-8'))
qs_pcce = json.load(open(os.path.join(PESQ, 'dados', 'pcce25_questoes_classificadas.json'), encoding='utf-8'))
qs_cbmto21 = json.load(open(os.path.join(PESQ, 'dados', 'cbmto21_questoes_classificadas.json'), encoding='utf-8'))
qs_pcmadeleg = json.load(open(os.path.join(PESQ, 'dados', 'pcma_deleg26_questoes_classificadas.json'), encoding='utf-8'))
qs_autoral = json.load(open(os.path.join(PESQ, 'dados', 'autorais_pcto_questoes.json'), encoding='utf-8'))
questoes = []
SOURCES = [
    ('pcma26', 'PC-MA 2026 — Oficial Investigador (Cebraspe)', 'PC-MA-2026-OFICIAL-INVESTIGADOR', 2026,
     'Oficial Investigador de Polícia (PC/MA)', CEBRASPE_PCMA, 'preliminar oficial', qs_pcma),
    ('cbmto22', 'CBM-TO 2022 — Oficial/Bombeiro, Cargo 1 (Cebraspe)', 'CBM-TO-2022-CARGO-1', 2022,
     'Oficial/Bombeiro (CBM/TO — cargo 1)', 'https://www.cebraspe.org.br/concursos/cbm_to_22', 'definitivo oficial', qs_cbmto),
    ('pcce25', 'PC-CE 2025 — Delegado (Cebraspe)', 'PC-CE-2025-DELEGADO', 2025,
     'Delegado de Polícia Civil (PC/CE)', 'https://www.cebraspe.org.br/concursos/pc_ce_25_delegado', 'definitivo oficial', qs_pcce),
    ('cbmto21', 'CBM-TO 2021 — Cargo 1 (Cebraspe)', 'CBM-TO-2021-CARGO-1', 2021,
     'Bombeiro Militar (CBM/TO — cargo 1)', 'https://www.cebraspe.org.br/concursos/cbm_to_21', 'definitivo oficial', qs_cbmto21),
    ('pcmadeleg26', 'PC-MA 2026 — Delegado (Cebraspe, prova análoga)', 'PC-MA-2026-DELEGADO', 2026,
     'Delegado de Polícia Civil (PC/MA)', 'https://www.cebraspe.org.br/concursos/pc_ma_26_delegado', 'definitivo oficial', qs_pcmadeleg),
    ('autoral', 'Questões autorais PCTO — não são oficiais (gabarito comentado pela equipe)', 'AUTORAL-PCTO', 2026,
     'Oficial Investigador (PC/TO) — reforço autoral', '', 'autoral — gabarito comentado', qs_autoral),
]
for prefix, prova, prova_id, ano, cargo, fonte_url, gab_status, raw in SOURCES:
    for q in raw:
        if q['escopo'] == 'fora':
            continue
        opcoes = {k: v for k, v in q['opcoes'].items() if v and k in 'ABCDE'}
        formato = 'A–E' if len(opcoes) == 5 else 'A–D'
        questoes.append({
            'id': f"{prefix}-{q['numero']}",
            'prova': prova,
            'prova_id': prova_id,
            'ano': ano,
            'banca': 'Autoral' if prefix == 'autoral' else 'Cebraspe',
            'origem': 'autoral' if prefix == 'autoral' else 'oficial',
            'cargo': cargo,
            'disciplina': q['disciplina_pcto'],
            'assunto': q['assunto_pcto'],
            'subtopico': q['subtopico_pcto'],
            'escopo': q['escopo'],
            'enunciado': q['comando'].strip(),
            'opcoes': opcoes,
            'gabarito': q['gabarito'],
            'formato': formato,
            'fonte_url': fonte_url,
            'status_gabarito': gab_status,
            'comentario': q.get('comentario', ''),
            'observacao': q.get('justificativa_classificacao', ''),
        })
NOTAS_ATUALIZACAO = {
    'pcma26-77': 'Nota de atualização (28/12/2026): questão aplicada antes da EC 142/2026, que alterou o art. 144 da Constituição e revogou a Polícia Ferroviária Federal. O gabarito oficial E corresponde ao texto anterior; para a prova de 2027, estude o art. 144 vigente (polícias penais e municipais; Susp no art. 144-A) — veja a Apostila, tópico “Defesa do Estado e das instituições democráticas”.',
}
for q in questoes:
    if q['id'] in NOTAS_ATUALIZACAO:
        q['nota_atualizacao'] = NOTAS_ATUALIZACAO[q['id']]
_n_of = sum(1 for q in questoes if q['origem'] == 'oficial')
_n_au = len(questoes) - _n_of
json.dump({'meta': {'total': len(questoes), 'oficiais': _n_of, 'autorais': _n_au,
                    'fontes': ['PC-MA 2026 — Oficial Investigador (Cebraspe, 81 questões A–E, gabaritos preliminares)',
                               'CBM-TO 2022 — Cargo 1 (Cebraspe, 19 questões A–D, gabarito definitivo): LP, Matemática e Tocantins',
                               'PC-CE 2025 — Delegado (Cebraspe, 27 questões A–E, gabarito definitivo): Penal, Processo Penal, Administrativo, Constitucional e Legislação Especial',
                               'CBM-TO 2021 — Cargo 1 (Cebraspe, 4 questões A–D, gabarito definitivo): Conhecimentos do Tocantins',
                               'PC-MA 2026 — Delegado (Cebraspe, 1 questão A–E, gabarito definitivo): Marco Civil da Internet (Informática — Legislação aplicada)',
                               'Questões autorais PCTO (24, identificadas como autorais, com gabarito comentado): Legislação Especial 10, Estatística 6 e Informática 8'],
                    'aviso': 'As questões oficiais são do Cebraspe (gabaritos oficiais). As 19 questões fora do edital PCTO da PC-MA foram excluídas; as questões da CBM-TO usam 4 alternativas (A–D) e servem de reforço — o PCTO usa 5 (A–E). As questões AUTORAIS estão marcadas como autorais e não são oficiais.'},
           'questoes': questoes}, open(os.path.join(OUT, 'questoes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Questões totais:', len(questoes), '| oficiais:', _n_of, '| autorais:', _n_au)

bank_counts = defaultdict(int)
for q in questoes:
    bank_counts[q['disciplina']] += 1
print('Questões no app:', len(questoes), dict(bank_counts))

# ---------------- cronograma base ----------------
def datetime_str_to_iso(s):
    d, m, y = s.split('/')
    return f'{y}-{m}-{d}'


semanas = []
with open(os.path.join(PESQ, 'dados', 'cronograma.csv'), encoding='utf-8') as f:
    for r in csv.DictReader(f):
        semanas.append({
            'semana': int(r['semana']),
            'inicio': datetime_str_to_iso(r['data_inicio']),
            'fim': datetime_str_to_iso(r['data_fim']),
            'fase': r['fase'],
            'foco': r['disciplinas_foco'],
            'meta_questoes': int(r['meta_questoes']),
            'redacao': int(r['redacao']),
            'taf': r['taf'],
            'revisao': r['revisao'],
            'marcos': [m.strip() for m in r['marcos_oficiais'].split(';') if m.strip()],
            'horas': int(r['horas_previstas']),
        })


# ---------------- geração do plano diário ----------------
DISC_NAMES = list(DISCIPLINAS.keys())
TARGET_H = {
    'Informática': 38, 'Língua Portuguesa': 28, 'Matemática e Raciocínio Lógico': 24,
    'Noções de Direito Penal': 22, 'Noções de Direito Processual Penal': 15,
    'Noções de Direito Constitucional': 15, 'Contabilidade Geral': 13,
    'Noções de Direito Administrativo': 13, 'Estatística': 12, 'Direitos Humanos': 9,
    'Legislação Especial': 9, 'História e Geografia do Tocantins': 9,
}
assert sum(TARGET_H.values()) == 207

# simulado por semana: (qtd_questoes, minutos)
SIMULADOS = {2: (10, 30), 4: (10, 30), 5: (20, 50), 8: (30, 70), 10: (40, 95), 13: (40, 95), 14: (80, 145), 15: (40, 95), 16: (80, 145), 17: (30, 85)}
assert sum(m for _, m in SIMULADOS.values()) == 840
# Rotina TAF definida pelo usuário: flexões e abdominais todos os dias (5 min/dia, seg–sáb) + 1 corrida por semana (quarta).
DAILY_TAF_MIN = 5
RUN_MIN = {w: (30 if w <= 5 else 35) for w in range(1, 18)}
assert sum(RUN_MIN.values()) + 17 * 6 * DAILY_TAF_MIN == 1080

TEMA_TITULOS = [
    ('t1', 'Uso proporcional da força e direitos humanos na atuação policial'),
    ('t2', 'Câmeras corporais e transparência na atividade policial'),
    ('t3', 'Cadeia de custódia da prova digital'),
    ('t4', 'Violência doméstica e medidas protetivas de urgência'),
    ('t5', 'Crimes cibernéticos e proteção de dados pessoais'),
    ('t6', 'Segurança pública na Constituição de 1988'),
    ('t7', 'Racismo, injúria racial e atuação da polícia judiciária'),
    ('t8', 'Prova digital, OSINT e respeito à privacidade'),
    ('t9', 'Combate à corrupção e probidade administrativa'),
    ('t10', 'Oficial Investigador: atribuições e limites constitucionais'),
]

# fase factors para distribuição semanal
PHASE_FACTORS = {
    'F1': {'Informática': 1.35, 'Língua Portuguesa': 1.25, 'Matemática e Raciocínio Lógico': 1.2, 'Noções de Direito Penal': 1.1,
           'Contabilidade Geral': 0.9, 'Estatística': 0.8, 'Noções de Direito Processual Penal': 0.7, 'Noções de Direito Constitucional': 0.9,
           'Noções de Direito Administrativo': 0.8, 'Direitos Humanos': 0.8, 'Legislação Especial': 0.6, 'História e Geografia do Tocantins': 0.6},
    'F2': {'Informática': 1.15, 'Língua Portuguesa': 1.05, 'Matemática e Raciocínio Lógico': 1.0, 'Noções de Direito Penal': 1.2,
           'Contabilidade Geral': 1.15, 'Estatística': 1.1, 'Noções de Direito Processual Penal': 1.2, 'Noções de Direito Constitucional': 1.15,
           'Noções de Direito Administrativo': 1.1, 'Direitos Humanos': 0.9, 'Legislação Especial': 0.7, 'História e Geografia do Tocantins': 0.7},
    'F3': {'Informática': 1.15, 'Língua Portuguesa': 1.05, 'Matemática e Raciocínio Lógico': 1.05, 'Noções de Direito Penal': 1.2,
           'Contabilidade Geral': 1.0, 'Estatística': 1.0, 'Noções de Direito Processual Penal': 1.1, 'Noções de Direito Constitucional': 1.05,
           'Noções de Direito Administrativo': 1.0, 'Direitos Humanos': 1.0, 'Legislação Especial': 1.0, 'História e Geografia do Tocantins': 1.0},
    'F4': {d: 1.0 for d in DISC_NAMES},
}
for d in DISC_NAMES:
    PHASE_FACTORS['F4'][d] = 1.15 if DISCIPLINAS[d]['prioridade'] == 'P3' else 1.0

# Passo 1: calcular minutos fixos por semana e margem de disciplinas
sem_fixed = {}
for s in semanas:
    w = s['semana']
    total = s['horas'] * 60
    taf = 6 * DAILY_TAF_MIN + RUN_MIN[w]
    red = s['redacao'] * 35
    sim = SIMULADOS.get(w, (0, 0))[1]
    fixed = taf + red + sim
    sem_fixed[w] = {'total': total, 'taf': taf, 'redacao': red, 'simulado': sim, 'fixed': fixed, 'disc': total - fixed}

# checar totais fixos
tot_taf = sum(v['taf'] for v in sem_fixed.values())
tot_red = sum(v['redacao'] for v in sem_fixed.values())
tot_sim = sum(v['simulado'] for v in sem_fixed.values())
tot_disc = sum(v['disc'] for v in sem_fixed.values())
print('Fixos: TAF h', tot_taf / 60, 'Redação h', tot_red / 60, 'Simulado h', tot_sim / 60, 'Disciplinas h', tot_disc / 60)
assert tot_taf == 1080 and tot_red == 840 and tot_sim == 840 and tot_disc == 12420

# Passo 2: IPF para matriz 17 x 12
col_target = [TARGET_H[d] * 60 for d in DISC_NAMES]
row_target = [sem_fixed[w]['disc'] for w in range(1, 18)]
mat = [[PHASE_FACTORS[semanas[i]['fase'][:2]][d] for d in DISC_NAMES] for i in range(17)]
for _ in range(200):
    # linhas
    for i in range(17):
        s = sum(mat[i])
        if s > 0:
            mat[i] = [x * row_target[i] / s for x in mat[i]]
    # colunas
    for j in range(12):
        s = sum(mat[i][j] for i in range(17))
        if s > 0:
            for i in range(17):
                mat[i][j] *= col_target[j] / s

# arredondar para múltiplos de 5 mantendo somas de linha e total aproximado
alloc_h = {}
for i, s in enumerate(semanas):
    raw = mat[i]
    rounded = [max(5, int(round(x / 5.0)) * 5) for x in raw]
    # ajustar diferença para row_target
    diff = row_target[i] - sum(rounded)
    order = sorted(range(12), key=lambda j: raw[j] - rounded[j], reverse=True)
    k = 0
    while diff != 0:
        j = order[k % 12]
        if diff > 0:
            rounded[j] += 5
            diff -= 5
        else:
            if rounded[j] > 5:
                rounded[j] -= 5
                diff += 5
        k += 1
    alloc_h[s['semana']] = {DISC_NAMES[j]: rounded[j] for j in range(12) if rounded[j] > 0}
# conferir colunas
col_check = defaultdict(int)
for w, dct in alloc_h.items():
    for d, m in dct.items():
        col_check[d] += m
print('Colunas (min) x alvo:', {d: (col_check[d], TARGET_H[d] * 60) for d in DISC_NAMES})
# ajuste fino de colunas trocando 5 min entre disciplinas dentro da mesma semana, se necessário
for d in DISC_NAMES:
    target = TARGET_H[d] * 60
    while col_check[d] < target:
        # achar disciplina com excesso em alguma semana onde d tenha espaço
        moved = False
        for w in range(1, 18):
            for e in DISC_NAMES:
                if e == d:
                    continue
                if col_check[e] > TARGET_H[e] * 60 and alloc_h[w].get(e, 0) > 5 and alloc_h[w].get(d, 0) >= 0:
                    alloc_h[w][e] -= 5
                    alloc_h[w][d] = alloc_h[w].get(d, 0) + 5
                    col_check[e] -= 5
                    col_check[d] += 5
                    moved = True
                    break
            if moved:
                break
        if not moved:
            break
    while col_check[d] > target:
        moved = False
        for w in range(1, 18):
            if alloc_h[w].get(d, 0) <= 5:
                continue
            for e in DISC_NAMES:
                if e == d:
                    continue
                if col_check[e] < TARGET_H[e] * 60:
                    alloc_h[w][d] -= 5
                    alloc_h[w][e] = alloc_h[w].get(e, 0) + 5
                    col_check[d] -= 5
                    col_check[e] += 5
                    moved = True
                    break
            if moved:
                break
        if not moved:
            break
print('Colunas após ajuste:', {d: (col_check[d], TARGET_H[d] * 60) for d in DISC_NAMES if col_check[d] != TARGET_H[d] * 60} or 'todas exatas')

# Passo 3: gerar atividades diárias
topic_ptr = {d: 0 for d in DISC_NAMES}
plano_semanas = []
act_counter = 0


def next_topic(d):
    tops = DISCIPLINAS[d]['topicos']
    t = tops[topic_ptr[d] % len(tops)]
    topic_ptr[d] += 1
    return t


def fmt_date(d):
    return d.isoformat()


for s in semanas:
    w = s['semana']
    ini = date.fromisoformat(s['inicio'])
    dias = [ini + timedelta(days=k) for k in range(6)]  # seg a sáb
    day_acts = {fmt_date(d): [] for d in dias}
    day_rem = {fmt_date(d): 150 for d in dias}
    # Sábado em semanas 1 e 17 tem 90 min (840 min = 5*150 + 90); nas demais, 150.
    sat = fmt_date(dias[5])
    if w in (1, 17):
        day_rem[sat] = 90
    # TAF diário: flexões e abdominais todos os dias (seg, ter, qui, sex, sáb = 5 min; quarta vai junto com a corrida)
    for di in [0, 1, 3, 4, 5]:
        ds = fmt_date(dias[di])
        act_counter += 1
        day_acts[ds].append({'id': f'a{act_counter:04d}', 'tipo': 'taf', 'subtipo': 'diario', 'disciplina': None, 'topico_id': None,
                             'titulo': 'TAF diário — flexões e abdominais',
                             'descricao': 'Rotina diária (5–8 min): flexões (4 ou 6 apoios, conforme seu plano) e abdominais, em séries leves. Faça também no domingo (série leve).',
                             'minutos': DAILY_TAF_MIN, 'questions_count': 0, 'aquecimento_revisao': False})
        day_rem[ds] -= DAILY_TAF_MIN
    # Corrida: 1x por semana (quarta), junto com a série diária de flexões e abdominais
    run_min = RUN_MIN[w]
    ds_run = fmt_date(dias[2])
    if w <= 4:
        run_desc = f'Corrida da semana ({run_min} min): 5 min de caminhada/aquecimento + trote leve de 15–20 min + volta à calma. É a sua única corrida da semana. Inclua também a série diária de flexões e abdominais (5 min).'
    elif w <= 9:
        run_desc = f'Corrida da semana ({run_min} min): aquecimento + trote contínuo de 20–25 min + volta à calma. É a sua única corrida da semana. Inclua também a série diária de flexões e abdominais (5 min).'
    elif w <= 14:
        run_desc = f'Corrida da semana ({run_min} min): aquecimento + 8–10 min em ritmo mais forte ou tiros curtos + volta à calma. É a sua única corrida da semana. Inclua também a série diária de flexões e abdominais (5 min).'
    else:
        run_desc = f'Corrida da semana ({run_min} min): aquecimento + teste/simulação de ritmo (12 min fortes ou 2.200/1.800 m) + volta à calma. É a sua única corrida da semana. Inclua também a série diária de flexões e abdominais (5 min).'
    act_counter += 1
    day_acts[ds_run].append({'id': f'a{act_counter:04d}', 'tipo': 'taf', 'subtipo': 'corrida', 'disciplina': None, 'topico_id': None,
                             'titulo': f'TAF — corrida da semana ({run_min} min) + flexões/abdominais',
                             'descricao': run_desc, 'minutos': run_min + DAILY_TAF_MIN, 'questions_count': 0, 'aquecimento_revisao': False})
    day_rem[ds_run] -= (run_min + DAILY_TAF_MIN)
    # Simulado: sábado
    sim_q, sim_min = SIMULADOS.get(w, (0, 0))
    if sim_min:
        act_counter += 1
        day_acts[sat].append({'id': f'a{act_counter:04d}', 'tipo': 'simulado', 'disciplina': None, 'topico_id': None,
                              'titulo': f'Simulado {w} — {sim_q} questões', 'descricao': f'Simulado com {sim_q} questões do banco oficial disponível. Faça sem consultar, cronometre e depois corrija.',
                              'minutos': sim_min, 'questions_count': sim_q, 'aquecimento_revisao': False})
        day_rem[sat] -= sim_min
    # Redação
    red_places = []
    if s['redacao'] >= 1:
        red_places.append(sat)
    if s['redacao'] >= 2:
        red_places.append(fmt_date(dias[3]))
    for idx, ds in enumerate(red_places):
        if day_rem[ds] < 35:
            for cand in [fmt_date(d) for d in dias]:
                if day_rem[cand] >= 35 and cand != ds:
                    ds = cand
                    break
        if day_rem[ds] >= 35:
            act_counter += 1
            day_acts[ds].append({'id': f'a{act_counter:04d}', 'tipo': 'redacao', 'disciplina': 'Produção textual', 'topico_id': None,
                                 'titulo': f'Redação — treino {idx + 1} da semana {w}',
                                 'descricao': 'Redação de até 15 linhas (20 pontos). Abra a atividade para ver o tema, escreva, autoavalie e calcule o NPD (mínimo 10,00).',
                                 'minutos': 35, 'questions_count': 0, 'aquecimento_revisao': False})
            day_rem[ds] -= 35
    # Disciplinas: distribuir minutos por dia de forma gulosa e exata
    quota = dict(alloc_h[w])
    day_disc = {ds: defaultdict(int) for ds in day_acts}
    while sum(quota.values()) > 0:
        avail_days = [ds for ds in day_acts if day_rem[ds] > 0]
        if not avail_days:
            raise RuntimeError(f'Sem capacidade na semana {w} com quota restante {sum(quota.values())}')
        target = max(avail_days, key=lambda ds: day_rem[ds])
        positive = [d for d in quota if quota[d] > 0]
        used = [d for d in positive if day_disc[target].get(d, 0) > 0]
        unused = [d for d in positive if day_disc[target].get(d, 0) == 0]
        if len(used) >= 2:
            pool = used
        else:
            pool = unused or positive
        d = max(pool, key=lambda x: quota[x])
        take = min(quota[d], day_rem[target], 50)
        if take < 5:
            take = min(quota[d], day_rem[target])
        day_disc[target][d] += take
        quota[d] -= take
        day_rem[target] -= take

    # Transformar cada par (dia, disciplina) em teoria + questões
    for ds in day_acts:
        for d, size in day_disc[ds].items():
            if size <= 0:
                continue
            if size >= 35 and bank_counts.get(d, 0) >= 3:
                qmins = max(15, int(round(size * 0.4 / 5.0)) * 5)
                qmins = min(qmins, size - 20)
                tmins = size - qmins
                top = next_topic(d)
                act_counter += 1
                day_acts[ds].append({'id': f'a{act_counter:04d}', 'tipo': 'teoria', 'disciplina': d, 'topico_id': top['id'],
                                     'titulo': f"{d} — {top['assunto']}", 'descricao': f"Estude: {top['subtopicos']}. Depois escreva um resumo de 5 linhas e crie 2 flashcards.",
                                     'minutos': tmins, 'questions_count': 0, 'aquecimento_revisao': True})
                act_counter += 1
                qcount = max(2, int(round(qmins / 4.1)))
                topic_qcount = sum(1 for q in questoes if q['disciplina'] == d and q['assunto'] == top['assunto'])
                qdesc = (f"Resolva {qcount} questões oficiais sobre {top['assunto']} e registre os erros." if topic_qcount
                         else f"Resolva {qcount} questões oficiais de {d} (o banco ainda não tem questões específicas do tópico '{top['assunto']}'; o app usa a disciplina).")
                day_acts[ds].append({'id': f'a{act_counter:04d}', 'tipo': 'questoes', 'disciplina': d, 'topico_id': top['id'],
                                     'titulo': f"Questões — {d}", 'descricao': qdesc,
                                     'minutos': qmins, 'questions_count': qcount, 'aquecimento_revisao': False,
                                     'foco_topico': topic_qcount > 0})
            else:
                top = next_topic(d)
                act_counter += 1
                day_acts[ds].append({'id': f'a{act_counter:04d}', 'tipo': 'teoria', 'disciplina': d, 'topico_id': top['id'],
                                     'titulo': f"{d} — {top['assunto']}",
                                     'descricao': f"Estude: {top['subtopicos']}. Sem banco suficiente de questões oficiais desta disciplina: faça resumo ativo e explique em voz alta.",
                                     'minutos': size, 'questions_count': 0, 'aquecimento_revisao': True,
                                     'pratica': 'resumo_ativo' if (size >= 35 and bank_counts.get(d, 0) < 3) else None})
    # checar somas
    for ds, acts in day_acts.items():
        total = sum(a['minutos'] for a in acts)
        if total != day_rem[ds] + total - total:  # noop
            pass
        # preencher minutos restantes com revisão/leitura leve? Não deve sobrar
        rem = day_rem[ds]
        if rem != 0:
            # adicionar bloco de revisão/leitura no dia
            if rem >= 10 and acts:
                acts.append({'id': f'a{act_counter:04d}', 'tipo': 'revisao_leve', 'disciplina': None, 'topico_id': None,
                             'titulo': 'Revisão leve / organização', 'descricao': 'Revise flashcards e anotações do dia.',
                             'minutos': rem, 'questions_count': 0, 'aquecimento_revisao': False})
                act_counter += 1
            day_rem[ds] = 0
    # ordenar atividades do dia: teoria/questoes primeiro? Manter TAF no fim; agrupar por tipo
    order = {'teoria': 0, 'questoes': 1, 'redacao': 2, 'simulado': 3, 'taf': 4, 'revisao_leve': 5}
    semana_obj = {
        'semana': w, 'inicio': s['inicio'], 'fim': s['fim'], 'fase': s['fase'], 'foco': s['foco'],
        'meta_questoes': s['meta_questoes'], 'redacao': s['redacao'], 'marcos': s['marcos'], 'horas': s['horas'],
        'dias': {},
    }
    for ds, acts in day_acts.items():
        acts.sort(key=lambda a: order.get(a['tipo'], 6))
        # marcar aquecimento de revisão apenas na primeira atividade de teoria do dia
        flag = True
        for a in acts:
            if a['tipo'] == 'teoria':
                a['aquecimento_revisao'] = flag
                flag = False
            else:
                a['aquecimento_revisao'] = False
        # motivo do dia
        for a in acts:
            a['dia'] = ds
            a['semana'] = w
            a['fase'] = s['fase']
        semana_obj['dias'][ds] = {'atividades': acts, 'minutos': sum(a['minutos'] for a in acts)}
    plano_semanas.append(semana_obj)

# Atribuir temas de redação em sequência (24 redações)
red_seq = 0
for s in plano_semanas:
    for ds, info in s['dias'].items():
        for a in info['atividades']:
            if a['tipo'] == 'redacao':
                tid, ttit = TEMA_TITULOS[red_seq % len(TEMA_TITULOS)]
                a['tema_id'] = tid
                a['tema_titulo'] = ttit
                a['redacao_num'] = red_seq + 1
                a['titulo'] = f'Redação — {ttit}'
                a['descricao'] = f'Tema: {ttit}. Escreva até 15 linhas, cronometre 35 min, autoavalie na rubrica e calcule o NPD (mínimo 10,00).'
                red_seq += 1
print('Redações com tema atribuído:', red_seq)

# validações
def all_days(plano_semanas):
    for s in plano_semanas:
        for ds, info in s['dias'].items():
            yield s, ds, info

tot_min = sum(info['minutos'] for _, _, info in all_days(plano_semanas))
tot_taf = sum(a['minutos'] for _, _, info in all_days(plano_semanas) for a in info['atividades'] if a['tipo'] == 'taf')
tot_red = sum(a['minutos'] for _, _, info in all_days(plano_semanas) for a in info['atividades'] if a['tipo'] == 'redacao')
tot_sim = sum(a['minutos'] for _, _, info in all_days(plano_semanas) for a in info['atividades'] if a['tipo'] == 'simulado')
tot_q = sum(a.get('questions_count', 0) for _, _, info in all_days(plano_semanas) for a in info['atividades'] if a['tipo'] == 'questoes')
print('Plano total min:', tot_min, '=', tot_min / 60, 'h | TAF', tot_taf, '| red', tot_red, '| sim', tot_sim, '| questões regulares', tot_q)
for s in plano_semanas:
    expected = s['horas'] * 60
    got = sum(d['minutos'] for d in s['dias'].values())
    assert got == expected, (s['semana'], got, expected)
    if s['semana'] == 1:
        print('Semana 1 dias:', {k: v['minutos'] for k, v in s['dias'].items()})
        for a in list(s['dias'].values())[0]['atividades']:
            print('  ', a['tipo'], a['minutos'], a['titulo'])
print('Plano OK: todas as semanas somam horas_previstas. Total =', tot_min / 60, 'h')

# trilha final
for nome, d in DISCIPLINAS.items():
    d['banco_questoes'] = bank_counts.get(nome, 0)
    d['topicos_count'] = len(d['topicos'])

json.dump({'meta': {'gerado_em': '2026-12-28', 'versao': '2026-12-28-v7', 'carga_total_horas': tot_min / 60, 'questoes_no_plano': tot_q,
                    'simulados_questoes': sum(q for q, _ in SIMULADOS.values()), 'redacoes': 24,
                    'taf_rotina': 'flexoes e abdominais todos os dias + 1 corrida por semana (quarta)'},
           'semanas': plano_semanas}, open(os.path.join(OUT, 'plano.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump({'meta': {'fonte': 'Edital PCTO, item 19.2; prova PC-MA 2026 para incidência', 'gerado_em': '2026-12-28'},
           'disciplinas': DISCIPLINAS, 'ordem': DISC_NAMES}, open(os.path.join(OUT, 'trilha.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# temas de redação
temas = [
    {'id': 't1', 'titulo': 'Uso proporcional da força e direitos humanos na atuação policial', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre o uso proporcional da força pela polícia e sua relação com os direitos humanos. Aborde, necessariamente, (1) fundamentos constitucionais e internacionais e (2) limites e controles da atuação policial.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't2', 'titulo': 'Câmeras corporais e transparência na atividade policial', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre o uso de câmeras corporais por policiais civis. Aborde (1) efeitos para a transparência e a prova e (2) desafios de implementação e proteção de dados.', 'fonte': 'Tema de treino inspirado em discussão pública e na prova PC-MA 2026 (não é previsão oficial)'},
    {'id': 't3', 'titulo': 'Cadeia de custódia da prova digital', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre a importância da cadeia de custódia para a prova digital. Aborde (1) o conceito e os procedimentos essenciais e (2) consequências da quebra da cadeia.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't4', 'titulo': 'Violência doméstica e medidas protetivas de urgência', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre a eficácia das medidas protetivas de urgência no enfrentamento à violência doméstica. Aborde (1) o papel da polícia e (2) a importância da rede de proteção.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't5', 'titulo': 'Crimes cibernéticos e proteção de dados pessoais', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre o enfrentamento aos crimes cibernéticos no Brasil. Aborde (1) os desafios investigativos e (2) a tensão entre investigação e proteção de dados pessoais.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't6', 'titulo': 'Segurança pública na Constituição de 1988', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre a segurança pública como dever do Estado e responsabilidade de todos (art. 144 da CF/1988). Aborde (1) a organização policial e (2) a integração entre os órgãos.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't7', 'titulo': 'Racismo, injúria racial e atuação da polícia judiciária', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre o tratamento penal do racismo e da injúria racial no Brasil. Aborde (1) a evolução legislativa e (2) o papel da investigação policial.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't8', 'titulo': 'Prova digital, OSINT e respeito à privacidade', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre o uso de fontes abertas (OSINT) na investigação policial. Aborde (1) possibilidades investigativas e (2) limites éticos e jurídicos.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't9', 'titulo': 'Combate à corrupção e probidade administrativa', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre o enfrentamento à corrupção na administração pública. Aborde (1) instrumentos de controle e (2) o papel da polícia judiciária.', 'fonte': 'Tema de treino (não é previsão oficial)'},
    {'id': 't10', 'titulo': 'Oficial Investigador: atribuições e limites constitucionais', 'comando': 'Redija texto dissertativo-argumentativo, em até 15 linhas, sobre as atribuições do Oficial Investigador de Polícia Civil e seus limites constitucionais. Aborde (1) a relevância da função e (2) a observância dos direitos fundamentais.', 'fonte': 'Tema de treino (não é previsão oficial)'},
]
json.dump({'meta': {'aviso': 'Temas de treino elaborados pela equipe; não são previsão oficial de tema.'}, 'temas': temas}, open(os.path.join(OUT, 'redacao_temas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# avisos iniciais
avisos = [
    {'id': 'av-edital', 'titulo': 'Edital nº 1 publicado', 'texto': 'Edital nº 1 – PCTO – Oficial Investigador de Polícia Civil (Cebraspe) disponibilizado em 18/12/2026 e publicado no DOE-TO nº 7.206, de 18/12/2026 (Suplemento).', 'fonte': 'Cebraspe / DOE-TO', 'url': EDITAL_URL, 'data': '2026-12-18', 'status': 'confirmado', 'tipo': 'edital'},
    {'id': 'av-contrato', 'titulo': 'Contrato nº 2555/2026 com o Cebraspe', 'texto': 'DOE-TO nº 7.210, de 23/12/2026, publica a designação de fiscais e gestor do Contrato nº 2555/2026 (Cebraspe), objeto: 452 vagas da PC/TO.', 'fonte': 'DOE-TO nº 7.210', 'url': 'https://doe.to.gov.br/diario/5858/download', 'data': '2026-12-23', 'status': 'confirmado', 'tipo': 'contrato'},
    {'id': 'av-sem-retificacao', 'titulo': 'Nenhuma retificação até 28/12/2026', 'texto': 'A API do Cebraspe lista apenas o edital de abertura e a versão VLibras; as edições 5855–5858 do DOE-TO não contêm retificação do PCTO. Reconsultar semanalmente.', 'fonte': 'API Cebraspe; DOE-TO', 'url': 'https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial', 'data': '2026-12-28', 'status': 'confirmado', 'tipo': 'monitoramento'},
    {'id': 'av-inscricao', 'titulo': 'Inscrições: 11/01 a 01/02/2027 (provável)', 'texto': 'Período previsto no Anexo I: 11/01/2027 (10h) a 01/02/2027 (18h). Taxa R$ 220,00; pagamento final provável em 26/02/2027.', 'fonte': 'Edital, Anexo I, p. 64', 'url': EDITAL_URL, 'data': '2027-01-11', 'status': 'provável', 'tipo': 'prazo'},
    {'id': 'av-provas', 'titulo': 'Provas objetiva e discursiva: 25/04/2027 (provável)', 'texto': 'Data provável do Anexo I. A banca pode alterar por edital; acompanhe os avisos oficiais.', 'fonte': 'Edital, Anexo I, p. 64', 'url': EDITAL_URL, 'data': '2027-04-25', 'status': 'provável', 'tipo': 'prazo'},
]
json.dump({'atualizado_em': '2026-12-28', 'avisos': avisos}, open(os.path.join(OUT, 'avisos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('Arquivos gerados em', OUT)
