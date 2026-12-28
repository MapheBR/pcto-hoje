# -*- coding: utf-8 -*-
"""Gera app/data/materiais.json — biblioteca de materiais verificados em 28/12/2026."""
import json
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'materiais.json')
EDITAL = 'https://cdn.cebraspe.org.br/concursos/pc_to_26_oficial/arquivos/9AA639E159051A4D037572AAB72400EC68C7C5BBDA6A371FFE7E92A2FFC723B6.pdf'
PCMA = 'https://www.cebraspe.org.br/concursos/pc_ma_26_investigador'
PLANALTO = 'https://www.planalto.gov.br/ccivil_03/'
CF = PLANALTO + 'constituicao/constituicao.htm'
CP = PLANALTO + 'decreto-lei/del2848compilado.htm'
CPP = PLANALTO + 'decreto-lei/del3689compilado.htm'

R = []
def add(id_, disciplina, tipo, titulo, url, gratuito, status, descricao, uso=''):
    R.append({'id': id_, 'disciplina': disciplina, 'tipo': tipo, 'titulo': titulo, 'url': url,
              'gratuito': gratuito, 'status': status, 'verificado_em': '28/12/2026', 'descricao': descricao, 'uso': uso})

# --- Comece por aqui / gerais ---
add('edital', 'Comece por aqui', 'Edital', 'Edital nº 1 – PCTO – Oficial Investigador (PDF, 68 pp.)', EDITAL, 'Sim', 'verificado',
    'Fonte primária do concurso: cargo, vagas, provas, TAF, cronograma e conteúdo programático.', 'Sempre que tiver dúvida sobre uma regra, vale o que está aqui.')
add('pcma', 'Comece por aqui', 'Prova oficial', 'Prova PC-MA 2026 — Oficial Investigador (Cebraspe)', PCMA, 'Sim', 'verificado',
    'Prova oficial A–E (100 questões, 45 gerais + 55 específicas) com gabaritos preliminares; origem das 81 questões A–E do app.', 'Use como referência de estilo e para questões extras.')
add('cbmto', 'Comece por aqui', 'Prova oficial', 'Prova CBM-TO 2022 — Cargo 1 (Cebraspe)', 'https://www.cebraspe.org.br/concursos/cbm_to_22', 'Sim', 'verificado',
    'Prova oficial A–D (50 questões) com gabarito definitivo; 19 questões de Língua Portuguesa, Matemática e Tocantins são usadas no app (reforço de conteúdo; o PCTO usa A–E).', 'Use para treinar os tópicos do Tocantins e reforçar Português e Matemática.')
add('cbmto21', 'Comece por aqui', 'Prova oficial', 'Prova CBM-TO 2021 — Cargo 1 (Cebraspe)', 'https://www.cebraspe.org.br/concursos/cbm_to_21', 'Sim', 'verificado',
    'Prova oficial A–D (50 questões) com gabarito definitivo; 4 questões de Conhecimentos do Tocantins (Q46, Q47, Q49 e Q50) integram o banco do app.', 'Use para reforçar História e Geografia do Tocantins.')
add('pcce', 'Comece por aqui', 'Prova oficial', 'Prova PC-CE 2025 — Delegado (Cebraspe)', 'https://www.cebraspe.org.br/concursos/pc_ce_25_delegado', 'Sim', 'verificado',
    'Prova oficial A–E (100 questões) com gabarito definitivo; 27 questões de conteúdo compatível com o edital PCTO (Penal, Processo Penal, Administrativo, Constitucional e Legislação Especial) integram o banco do app. Cargo análogo (Delegado), não é prova de Oficial Investigador.', 'Use para reforçar Direito e Legislação; desconsidere questões específicas do Ceará ou de outros ramos.')
add('evg', 'Comece por aqui', 'Curso gratuito', 'Escola Virtual de Governo (EV.G / ENAP) — catálogo', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado',
    'Portal de cursos gratuitos e autoinstrucionais do governo federal (Informática, Administração, Direitos Humanos, redação oficial e outros).', 'Procure o curso pelo nome da disciplina no catálogo; os preços/regras são do portal.')
add('cebraspe', 'Comece por aqui', 'Banca', 'Cebraspe — página do concurso PC/TO Oficial Investigador', 'https://www.cebraspe.org.br/concursos/pc_to_26_oficial', 'Sim', 'verificado',
    'Portal oficial da banca para editais, comunicados, gabaritos e resultados.', 'Confira antes de cada marco do cronograma.')
add('planalto', 'Comece por aqui', 'Legislação', 'Planalto — legislação federal', 'https://www.planalto.gov.br/', 'Sim', 'verificado',
    'Textos compilados de Constituição, códigos e leis federais.', 'Estude sempre pela redação vigente e notes as alterações.')

# --- Informática ---
add('info-cursoemvideo', 'Informática', 'Curso gratuito', 'Curso em Vídeo — cursos gratuitos', 'https://www.cursoemvideo.com/cursos/', 'Sim', 'verificado',
    'Cursos gratuitos de informática básica, hardware, redes e programação (emissão de certificado é paga).', 'Comece por Hardware e Excel; vídeos podem complementar Windows e redes.')
add('info-excel', 'Informática', 'Curso gratuito', 'Curso em Vídeo — Excel [40 horas]', 'https://www.cursoemvideo.com/curso/excell/', 'Sim', 'verificado',
    'Curso gratuito de Excel (planilhas, fórmulas e funções).', 'Apoio direto ao tópico Microsoft 365 (Excel) do edital.')
add('info-cert', 'Informática', 'Portal oficial', 'CERT.br — segurança na Internet', 'https://cert.br/', 'Sim', 'verificado',
    'Centro de estudos, resposta e tratamento de incidentes de segurança (NIC.br).', 'Conteúdo de apoio para segurança da informação, malware e golpes.')
add('info-nic', 'Informática', 'Portal oficial', 'NIC.br', 'https://www.nic.br/', 'Sim', 'verificado', 'Núcleo de Informação e Coordenação do Ponto BR — materiais e indicadores de Internet.', 'Apoio a redes, Internet e estatísticas de uso.')
add('info-cgi', 'Informática', 'Portal oficial', 'CGI.br', 'https://www.cgi.br/', 'Sim', 'verificado', 'Comitê Gestor da Internet no Brasil.', 'Apoio a governança e uso da Internet.')
add('info-anpd', 'Informática', 'Portal oficial', 'ANPD — Autoridade Nacional de Proteção de Dados', 'https://www.gov.br/anpd/pt-br', 'Sim', 'verificado', 'Orientações oficiais sobre LGPD e proteção de dados.', 'Complementa a Lei 13.709/2018 (LGPD).')
add('info-bcb', 'Informática', 'Portal oficial', 'Banco Central do Brasil', 'https://www.bcb.gov.br/', 'Sim', 'verificado', 'Normas e informações sobre criptoativos e sistema financeiro.', 'Apoio ao tópico criptoativos.')
add('info-marcocivil', 'Informática', 'Legislação', 'Marco Civil da Internet (Lei 12.965/2014)', PLANALTO + '_ato2011-2014/2014/lei/l12965.htm', 'Sim', 'verificado', 'Lei do Marco Civil da Internet.', 'Leia na íntegra os artigos citados no edital.')
add('info-lgpd', 'Informática', 'Legislação', 'LGPD (Lei 13.709/2018)', PLANALTO + '_ato2015-2018/2018/lei/l13709.htm', 'Sim', 'verificado', 'Lei Geral de Proteção de Dados Pessoais.', 'Foque nos conceitos de controlador, operador, tratamento e dados sensíveis.')
add('info-12737', 'Informática', 'Legislação', 'Lei 12.737/2012 — delitos informáticos', PLANALTO + '_ato2011-2014/2012/lei/l12737.htm', 'Sim', 'verificado', 'Alterou o Código Penal para tipificar invasão de dispositivo e outros crimes digitais.', 'Leia em conjunto com os crimes cibernéticos.')
add('info-d8771', 'Informática', 'Legislação', 'Decreto 8.771/2016 — regulamento do Marco Civil', PLANALTO + '_ato2015-2018/2016/decreto/d8771.htm', 'Sim', 'verificado', 'Regulamenta o Marco Civil da Internet.', 'Apoio para guarda de registros e proteção de dados.')
add('info-budapeste', 'Informática', 'Legislação', 'Decreto 11.491/2023 — Convenção de Budapeste', PLANALTO + '_ato2023-2026/2023/decreto/d11491.htm', 'Sim', 'verificado', 'Promulga a Convenção sobre o Cibercrime.', 'Apoio a crimes cibernéticos e cooperação internacional.')

# --- Língua Portuguesa ---
add('lp-noslen', 'Língua Portuguesa', 'Videoaula gratuita', 'Professor Noslen — canal no YouTube', 'https://www.youtube.com/@ProfessorNoslen', 'Sim', 'verificado',
    'Canal com aulas gratuitas de gramática, interpretação, redação e revisão para concursos/ENEM.', 'Use para revisar pontos específicos (crase, concordância, pontuação, coesão).')
add('lp-evg', 'Língua Portuguesa', 'Curso gratuito', 'EV.G — cursos de Língua Portuguesa e redação oficial', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado',
    'Cursos autoinstrucionais gratuitos (procure por “redação oficial”, “português” ou “comunicação escrita”).', 'Complementa o Manual de Redação da Presidência da República.')
add('lp-mrpr', 'Língua Portuguesa', 'Manual oficial', 'Manual de Redação da Presidência da República (MRPR) — 3ª edição (PDF, 1,8 MB)', 'https://portaldalegislacao.presidencia.gov.br/assets/docs/manual-de-redacao.pdf', 'Sim', 'verificado',
    'Manual oficial da Presidência da República (3ª edição, aprovada pela Portaria nº 1.369/2018), hospedado no Portal da Legislação da Presidência. Link verificado em 28/12/2026 (HTTP 200).', 'Estude correspondência oficial: tipos de expediente, pronomes de tratamento, fechos, clareza, concisão, formalidade e impessoalidade.')
add('lp-mrpr-servico', 'Língua Portuguesa', 'Portal oficial', 'Gov.br — Consultar o Manual de Redação da Presidência da República', 'https://www.gov.br/pt-br/servicos/consultar-o-manual-de-redacao-da-presidencia-da-republica', 'Sim', 'verificado',
    'Página oficial de serviço do Governo Federal com orientações e acesso ao Manual de Redação.', 'Use como porta de entrada oficial; o PDF está no link acima.')

# --- Matemática e Raciocínio Lógico ---
add('mrl-khanmath', 'Matemática e Raciocínio Lógico', 'Curso gratuito', 'Khan Academy — Matemática (pt-BR)', 'https://pt.khanacademy.org/math', 'Sim', 'verificado',
    'Aulas e exercícios gratuitos de matemática básica, funções, geometria, estatística e probabilidade.', 'Reforce pré-requisitos (frações, porcentagem, equações e funções).')
add('mrl-khanstat', 'Matemática e Raciocínio Lógico', 'Curso gratuito', 'Khan Academy — Estatística e probabilidade', 'https://pt.khanacademy.org/math/statistics-probability', 'Sim', 'verificado',
    'Curso gratuito de estatística descritiva e probabilidade.', 'Apoio direto aos tópicos de probabilidade e estatística do edital.')
add('mrl-evg', 'Matemática e Raciocínio Lógico', 'Curso gratuito', 'EV.G — cursos de raciocínio lógico e matemática', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado',
    'Cursos gratuitos de matemática financeira, raciocínio lógico e estatística básica (buscar no catálogo).', 'Use quando travar em um tópico específico.')

# --- Contabilidade Geral ---
add('cont-cfc', 'Contabilidade Geral', 'Portal oficial', 'Conselho Federal de Contabilidade (CFC)', 'https://cfc.org.br/', 'Sim', 'verificado',
    'Portal oficial com NBCs, pronunciamentos e orientações contábeis.', 'Consulte as NBCs gerais e de convergência com padrões internacionais.')
add('cont-evg', 'Contabilidade Geral', 'Curso gratuito', 'EV.G — cursos de contabilidade e gestão', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado',
    'Cursos gratuitos de contabilidade geral, orçamento e gestão (buscar no catálogo).', 'Bom ponto de partida para iniciantes em contabilidade.')
add('cont-edital', 'Contabilidade Geral', 'Edital', 'Edital PCTO — Contabilidade Geral (itens 1–11)', EDITAL, 'Sim', 'verificado',
    'Lista oficial dos 11 tópicos de Contabilidade Geral.', 'Estude na ordem: patrimônio → fatos → contas → escrituração → BP → DRE.')

# --- Estatística ---
add('est-khan', 'Estatística', 'Curso gratuito', 'Khan Academy — Estatística e probabilidade', 'https://pt.khanacademy.org/math/statistics-probability', 'Sim', 'verificado',
    'Aulas e exercícios gratuitos de estatística descritiva, probabilidade e amostragem.', 'Comece por medidas de posição/dispersão e probabilidade básica.')
add('est-evg', 'Estatística', 'Curso gratuito', 'EV.G — cursos de estatística', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado',
    'Cursos gratuitos de estatística básica e análise de dados (buscar no catálogo).', 'Complementa a prática com questões.')

# --- Direito Penal / CPP / Administrativo / Constitucional ---
add('pen-cp', 'Noções de Direito Penal', 'Legislação', 'Código Penal (Decreto-Lei 2.848/1940)', CP, 'Sim', 'verificado', 'Texto compilado do Código Penal.', 'Leia a parte geral e os crimes em espécie indicados no edital.')
add('pen-dizer', 'Noções de Direito Penal', 'Jurisprudência', 'Dizer o Direito — informativos e jurisprudência comentada', 'https://www.dizerodireito.com.br/', 'Sim', 'verificado',
    'Site com informativos do STF/STJ comentados e busca de jurisprudência para concursos.', 'Use para jurisprudência cobrada em Penal, CPP, Administrativo e Constitucional.')
add('cpp-cpp', 'Noções de Direito Processual Penal', 'Legislação', 'Código de Processo Penal (Decreto-Lei 3.689/1941)', CPP, 'Sim', 'verificado', 'Texto compilado do CPP.', 'Foque em inquérito, prova, prisões, cautelares e cadeia de custódia.')
add('cpp-dizer', 'Noções de Direito Processual Penal', 'Jurisprudência', 'Dizer o Direito — jurisprudência comentada', 'https://www.dizerodireito.com.br/', 'Sim', 'verificado', 'Informativos e julgados comentados.', 'Pesquise por “inquérito”, “prova”, “prisão temporária” e “cadeia de custódia”.')
add('adm-leis', 'Noções de Direito Administrativo', 'Legislação', 'Planalto — Improbidade (8.429/1992), Processo Administrativo (9.784/1999) e Licitações (14.133/2021)', PLANALTO + '_ato2019-2022/2021/lei/l14133.htm', 'Sim', 'verificado',
    'Principais leis federais de Direito Administrativo cobradas no edital.', 'Links diretos das leis também aparecem no Mapa de Conhecimento.')
add('adm-evg', 'Noções de Direito Administrativo', 'Curso gratuito', 'EV.G — cursos de administração pública', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado', 'Cursos gratuitos de gestão pública, licitações e ética.', 'Use para fundamentos de Estado, administração pública e controle.')
add('const-cf', 'Noções de Direito Constitucional', 'Legislação', 'Constituição Federal de 1988', CF, 'Sim', 'verificado', 'Texto compilado da CF/1988.', 'Leia os títulos I a IV e o art. 144 (segurança pública).')
add('const-dizer', 'Noções de Direito Constitucional', 'Jurisprudência', 'Dizer o Direito — jurisprudência comentada', 'https://www.dizerodireito.com.br/', 'Sim', 'verificado', 'Informativos e julgados do STF comentados.', 'Apoio para direitos e garantias fundamentais e administração pública.')

# --- Direitos Humanos ---
add('dh-cf', 'Direitos Humanos', 'Legislação', 'Constituição Federal — direitos fundamentais (art. 5º e seguintes)', CF, 'Sim', 'verificado', 'Texto constitucional dos direitos e garantias fundamentais.', 'Base para o tópico “DH na CF”.')
add('dh-pndh', 'Direitos Humanos', 'Legislação', 'Decreto 7.037/2009 — PNDH-3', PLANALTO + '_ato2007-2010/2009/decreto/d7037.htm', 'Sim', 'verificado', 'Programa Nacional de Direitos Humanos (PNDH-3).', 'Leia os eixos e diretrizes; relacione com segurança pública e DH.')
add('dh-mdhc', 'Direitos Humanos', 'Portal oficial', 'Ministério dos Direitos Humanos e da Cidadania (MDHC)', 'https://www.gov.br/mdh/pt-br', 'Sim', 'verificado', 'Portal oficial de direitos humanos, políticas para grupos vulneráveis e publicações.', 'Apoio para grupos vulneráveis e políticas nacionais.')
add('dh-evg', 'Direitos Humanos', 'Curso gratuito', 'EV.G — cursos de direitos humanos', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado', 'Cursos gratuitos sobre direitos humanos, gênero, raça e políticas públicas.', 'Complementa teoria geral e grupos vulneráveis.')

# --- Legislação Especial ---
add('leg-lonpc', 'Legislação Especial', 'Legislação', 'Lei 14.735/2023 — Lei Orgânica Nacional das Polícias Civis', PLANALTO + '_ato2023-2026/2023/lei/l14735.htm', 'Sim', 'verificado', 'LONPC: organização, carreiras, atribuições e formação das polícias civis.', 'Leia os artigos sobre cargos, atribuições e corregedoria.')
add('leg-4653', 'Legislação Especial', 'Legislação', 'Lei Estadual 4.653/2025 — adaptação à LONPC (PDF ALETO)', 'https://www.al.to.leg.br/arquivos/lei_4653-2025_74383.PDF', 'Sim', 'verificado', 'Cria/unifica o cargo de Oficial Investigador, quadro permanente e subsídios.', 'Lei mais recente e diretamente ligada ao cargo; leia na íntegra.')
add('leg-3461', 'Legislação Especial', 'Legislação', 'Lei Estadual 3.461/2019 — Estatuto dos Servidores da Polícia Civil do TO (PDF ALETO)', 'https://www.al.to.leg.br/arquivos/lei_3461-2019_62254.PDF', 'Sim', 'verificado',
    'Estatuto dos servidores da PC/TO, publicado no DOE nº 5.345, de 25/04/2019. Link oficial do ALETO verificado em 28/12/2026 (PDF, 480.514 bytes).', 'Leia junto com a Lei 4.653/2025, que alterou o Estatuto e criou o cargo de Oficial Investigador; confira a versão compilada.')
add('leg-ssp', 'Legislação Especial', 'Portal oficial', 'SSP-TO — página de Leis', 'https://www.to.gov.br/ssp/leis/4od6rsdfgupy', 'Sim', 'verificado',
    'Página oficial da Secretaria da Segurança Pública do TO com arquivos de leis, incluindo a Lei 3.461/2019.', 'Use como segunda via para baixar o Estatuto e outras leis da PC/TO.')
add('leg-aleto', 'Legislação Especial', 'Portal oficial', 'ALETO — Assembleia Legislativa do Tocantins', 'https://www.al.to.leg.br/', 'Sim', 'verificado', 'Portal oficial de legislação estadual do Tocantins.', 'Busque leis estaduais e acompanhe alterações.')

# --- História e Geografia do TO ---
add('hg-to', 'História e Geografia do Tocantins', 'Portal oficial', 'Governo do Tocantins', 'https://www.to.gov.br/', 'Sim', 'verificado', 'Portal oficial do Estado: notícias, dados e informações institucionais.', 'Apoio para atualidades, economia e organização do Estado.')
add('hg-aleto', 'História e Geografia do Tocantins', 'Portal oficial', 'ALETO — Assembleia Legislativa do Tocantins', 'https://www.al.to.leg.br/', 'Sim', 'verificado', 'Legislação e história política do Tocantins.', 'Pesquise atos e leis sobre criação do Estado, regiões e patrimônio.')
add('hg-naturatins', 'História e Geografia do Tocantins', 'Portal oficial', 'Instituto Natureza do Tocantins (Naturatins)', 'https://naturatins.to.gov.br/', 'Sim', 'verificado', 'Meio ambiente, unidades de conservação e recursos naturais do TO.', 'Apoio aos tópicos de questão ambiental e unidades de conservação.')
add('hg-iphan', 'História e Geografia do Tocantins', 'Portal oficial', 'IPHAN — patrimônio histórico e cultural', 'https://www.gov.br/iphan/pt-br', 'Sim', 'verificado', 'Patrimônio cultural reconhecido no Tocantins.', 'Apoio ao tópico patrimônio histórico e cultural.')
add('hg-ibge', 'História e Geografia do Tocantins', 'Portal oficial', 'IBGE — Tocantins (cidades e estados)', 'https://www.ibge.gov.br/cidades-e-estados/to.html', 'Sim', 'manual', 'Dados populacionais, econômicos e geográficos do Tocantins.', 'O acesso automatizado foi bloqueado (HTTP 403); abra manualmente no navegador.')
add('hg-evg', 'História e Geografia do Tocantins', 'Curso gratuito', 'EV.G — cursos sobre Tocantins e desenvolvimento regional', 'https://www.escolavirtual.gov.br/catalogo', 'Sim', 'verificado', 'Cursos gratuitos de desenvolvimento regional e gestão pública.', 'Busque “Tocantins”, “Cerrado” ou “desenvolvimento regional”.')

# --- Questões / plataformas ---
add('q-tec', 'Questões e plataformas', 'Plataforma de questões', 'Tec Concursos', 'https://www.tecconcursos.com.br/', 'Parcial', 'verificado', 'Plataforma de questões para concursos (parte gratuita e planos pagos; preços não auditados).', 'Use para filtrar questões Cebraspe por disciplina; confira os termos do site.')
add('q-gran', 'Questões e plataformas', 'Plataforma de questões', 'Gran Cursos Online', 'https://www.grancursosonline.com.br/', 'Parcial', 'verificado', 'Cursos e banco de questões (gratuito e pago; preços não auditados).', 'Alternativa para treinar questões quando o banco oficial faltar em alguma disciplina.')
add('q-estrategia', 'Questões e plataformas', 'Plataforma de questões', 'Estratégia Concursos', 'https://www.estrategiaconcursos.com.br/', 'Parcial', 'verificado', 'Cursos e sistema de questões (gratuito e pago; preços não auditados).', 'Verifique a disponibilidade de questões do cargo Oficial Investigador antes de assinar.')

DATA = {
    'meta': {
        'atualizado_em': '28/12/2026',
        'aviso': 'Links verificados por requisição HTTP em 28/12/2026 (exceto os marcados como “manual” ou “pendente”). Status e regras dos sites podem mudar; confirme antes de pagar ou baixar qualquer material. O app não hospeda conteúdo de terceiros.',
        'como_estudar': [
            'Abra Hoje e faça a atividade atual: leia o material indicado e conclua a teoria.',
            'Na teoria, escreva seu resumo de 3–5 linhas no campo “Seu resumo/anotação” — isso vale mais do que reler.',
            'Resolva as questões sem consultar; registre a causa de cada erro no caderno de erros.',
            'Volte na Revisão (D1, D3, D7…) e use o Cronograma para saber o foco da semana e o tema da redação.',
            'Use os materiais abaixo como apoio pontual; em Direito, a lei seca é a base; em Português e redação, treine escrevendo.',
        ],
    },
    'recursos': R,
    'alertas_pendentes': [
        {'titulo': 'IBGE — Tocantins', 'texto': 'O IBGE bloqueou acesso automatizado (HTTP 403) em 28/12/2026. Abra manualmente https://www.ibge.gov.br/cidades-e-estados/to.html no navegador.'},
    ],
}
json.dump(DATA, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Materiais gerados:', len(R), 'em', OUT)
