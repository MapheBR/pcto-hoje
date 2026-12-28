# -*- coding: utf-8 -*-
"""Gera app/data/resumos.json — resumos essenciais por disciplina para orientar o estudo na teoria.
Material de apoio elaborado pela equipe; não substitui a lei seca, o edital nem os materiais indicados.
"""
import json
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'resumos.json')

R = {
    'Informática': {
        'essencial': [
            'Windows 10/11: área de trabalho, Explorador de Arquivos, atalhos, permissões (NTFS), Configurações/Painel de Controle e backups.',
            'Microsoft 365: Word (estilos, referências, revisão), Excel (referências relativas/absolutas, SOMA, SE, CONT.SE, PROCV/PROCX, gráficos) e PowerPoint.',
            'Redes e Internet: IPv4/IPv6, DNS, DHCP, NAT/CGNAT, HTTP/HTTPS, SMTP/IMAP, proxy, VPN e Tor; nuvem e sincronização; cabeçalho de e-mail e registros de conexão.',
            'Segurança da informação: confidencialidade, integridade e disponibilidade; MFA; criptografia simétrica × assimétrica; hash; certificado/assinatura digital; malware (vírus, worm, trojan, ransomware) e engenharia social.',
            'Evidências digitais: preservação, metadados, hash, isolamento e cadeia de custódia (CPP, arts. 158-A a 158-F).',
            'Legislação aplicada: Marco Civil da Internet (Lei 12.965/2014 e Decreto 8.771/2016), LGPD (Lei 13.709/2018), Lei 12.737/2012 e Convenção de Budapeste (Decreto 11.491/2023).',
            'Criptoativos: blockchain, carteiras, chaves públicas/privadas, UTXO (Bitcoin) e exchanges; IA: aprendizado supervisionado × não supervisionado e riscos.',
        ],
        'como_cai': 'Questões com situações práticas (arquivos, redes, nuvem, evidências, LGPD, criptoativos) e pegadinhas de conceito. Não basta decorar: entenda o porquê de cada protocolo/regra.',
        'keywords': 'Windows · Excel · IPv6 · DNS · firewall · malware · hash · cadeia de custódia · LGPD · Marco Civil · OSINT · criptoativos',
    },
    'Língua Portuguesa': {
        'essencial': [
            'Interpretação: ideia central, argumentos, inferências e paráfrase. Evite extrapolar o que o texto não diz.',
            'Coesão: referenciação (pronomes, elipse, repetição), conectivos (causa, oposição, conclusão, condição) e sequenciação dos parágrafos.',
            'Pontuação: vírgula (adjuntos, coordenadas, orações deslocadas), ponto e vírgula (enumeração/contraste), dois-pontos (explicação), travessão e aspas.',
            'Morfossintaxe: classes de palavras, concordância verbal/nominal, regência, crase, colocação pronominal e reescrita sem alterar sentido.',
            'Correspondência oficial (MRPR): clareza, concisão, formalidade, impessoalidade e uso adequado do padrão oficial; evitar jargão burocrático.',
            'Na redação do PCTO: até 15 linhas, 20 pontos; NPD = NC − (4 × NE ÷ TL); erros de modalidade escrita derrubam a nota proporcionalmente.',
        ],
        'como_cai': 'Texto-base + questões de compreensão, coesão, reescrita e correspondência oficial. Em CBM-TO 2022 (Q10) foi cobrado diretamente o MRPR (jargão burocrático).',
        'keywords': 'interpretação · coesão · pontuação · concordância · reescrita · redação oficial · MRPR · NPD',
    },
    'Matemática e Raciocínio Lógico': {
        'essencial': [
            'Conjuntos, porcentagem, razão/proporção, divisão proporcional e regra de três simples/composta.',
            'Equações e inequações de 1º e 2º graus; sistemas lineares; funções afim/quadrática e leitura de gráficos.',
            'Contagem: princípio fundamental da contagem, arranjos, permutações e combinações; PA e PG (termo geral e soma).',
            'Probabilidade: P(A) = casos favoráveis ÷ casos possíveis; complementar, união, condicional e independência.',
            'Lógica sentencial: proposições, conectivos (¬, ∧, ∨, →, ↔), tabela-verdade, equivalências, contrapositiva e Leis de Morgan (¬(p∧q) ≡ ¬p∨¬q; ¬(p∨q) ≡ ¬p∧¬q).',
            'Lógica de primeira ordem: quantificadores ∀ (todo) e ∃ (existe); negação de “todo A é B” = “existe A que não é B”.',
        ],
        'como_cai': 'Problemas contextualizados (ex.: câmeras, boletins, códigos) e lógica proposicional/quantificadores. Treine contas sem calculadora e leia o comando com atenção.',
        'keywords': 'porcentagem · regra de três · PA/PG · análise combinatória · probabilidade · proposições · De Morgan · quantificadores',
    },
    'Contabilidade Geral': {
        'essencial': [
            'Equação fundamental: Ativo = Passivo + Patrimônio Líquido (aplicações de recursos = bens + direitos; origens = obrigações + PL).',
            'Atos administrativos não alteram o PL; fatos contábeis alteram: permutativos (não alteram PL), modificativos (aumentam/diminuem PL) e mistos.',
            'Contas: débito/crédito; contas devedoras (ativo, despesas) e credoras (passivo, PL, receitas); método das partidas dobradas.',
            'Escrituração: livro Diário e Razão; balancete de verificação; regime de competência (receitas/despesas no fato gerador).',
            'Balanço patrimonial: ativo (circulante e não circulante), passivo (circulante e não circulante) e PL.',
            'DRE: receitas − deduções − custos − despesas = resultado; normas brasileiras de contabilidade (NBCs/CFC).',
        ],
        'como_cai': 'Equação fundamental, classificação de fatos, contabilização de uma operação, ativo circulante, composição da DRE e conceitos de contas/escrituração.',
        'keywords': 'ativo = passivo + PL · fato permutativo · modificativo · misto · débito/crédito · Diário · Balanço · DRE · competência',
    },
    'Estatística': {
        'essencial': [
            'Descritiva: população × amostra, variáveis, tabelas/gráficos; média, mediana e moda; amplitude, variância, desvio-padrão e coeficiente de variação.',
            'Probabilidade: espaço amostral, eventos, axiomas, probabilidade condicional P(A|B) = P(A∩B)/P(B) e independência P(A∩B) = P(A)·P(B).',
            'Variáveis aleatórias e distribuições usuais (binomial, Poisson, normal, exponencial): reconheça o contexto e a fórmula básica.',
            'Amostragem: aleatória simples, sistemática, estratificada (proporcional ou ótima de Neyman) e por conglomerados.',
            'Cuidado com viés de amostragem e com a diferença entre estimador e parâmetro.',
        ],
        'como_cai': 'Questões de cálculo direto (média/mediana, probabilidade) e de identificação da técnica de amostragem correta (ex.: estratificada com alocação de Neyman).',
        'keywords': 'média · mediana · variância · probabilidade condicional · Poisson · exponencial · amostragem estratificada · Neyman',
    },
    'Noções de Direito Constitucional': {
        'essencial': [
            'CF/1988: escrita, promulgada, rígida, analítica; princípios fundamentais (arts. 1º a 4º): soberania, cidadania, dignidade, separação de poderes, objetivos fundamentais.',
            'Direitos e garantias (art. 5º): igualdade, legalidade, devido processo legal, contraditório/ampla defesa, presunção de inocência e remédios constitucionais (HC, MS, habeas data, MI, ação popular).',
            'Organização do Estado: União, estados, DF e municípios; bens da União (art. 20) e dos estados (art. 26); competências legislativas.',
            'Administração pública (arts. 37 a 41): princípios expressos (LIMPE), concurso público, acumulação de cargos, teto e responsabilidade.',
            'Poderes: Executivo, Legislativo e Judiciário; funções essenciais à justiça (MP, advocacia pública e Defensoria).',
            'Segurança pública (art. 144, com a EC 142/2026): dever do Estado, direito e responsabilidade de todos, em cooperação federativa; órgãos: Polícia Federal, Polícia Rodoviária Federal, polícias civis, polícias militares e bombeiros militares, polícias penais e polícias municipais; Susp no art. 144-A.',
            'Tratados de direitos humanos: art. 5º, §§ 2º a 4º; EC 45/2004 e quórum de 3/5 em dois turnos.',
        ],
        'como_cai': 'Julgados do STF, remédios constitucionais, segurança pública (art. 144), bens dos estados e acumulação de cargos. Leia o texto constitucional.',
        'keywords': 'princípios fundamentais · art. 5º · remédios constitucionais · LIMPE · acumulação · art. 144 · segurança pública · bens dos estados',
    },
    'Noções de Direito Administrativo': {
        'essencial': [
            'Estado, governo e administração pública; centralização × descentralização; concentração × desconcentração; administração direta × indireta.',
            'Ato administrativo: requisitos (competência, finalidade, forma, motivo e objeto); atributos (presunção de legitimidade, imperatividade, autoexecutoriedade e tipicidade); anulação (ilegalidade) × revogação (conveniência/oportunidade).',
            'Poderes: hierárquico, disciplinar, regulamentar e de polícia (ordem, consentimento, fiscalização e sanção).',
            'Responsabilidade civil do Estado: objetiva (teoria do risco administrativo); excludentes (culpa exclusiva da vítima, caso fortuito/força maior, fato de terceiro); ação regressiva.',
            'Improbidade administrativa (Lei 8.429/1992, alterada pela Lei 14.230/2021): exige dolo; espécies de atos; sanções.',
            'Licitações e contratos (Lei 14.133/2021): modalidades (concorrência, concurso, leilão, diálogo competitivo e pregão) e princípios.',
            'Processo administrativo (Lei 9.784/1999): princípios, fases, prazos e recursos; cargo, emprego e função pública.',
        ],
        'como_cai': 'Casos hipotéticos sobre licença, poder de polícia, responsabilidade do Estado, diálogo competitivo, poder disciplinar e improbidade.',
        'keywords': 'ato administrativo · poder de polícia · responsabilidade objetiva · improbidade · Lei 14.133/2021 · diálogo competitivo · poder disciplinar',
    },
    'Noções de Direito Penal': {
        'essencial': [
            'Princípios: legalidade (art. 1º CP), anterioridade, irretroatividade (salvo lei mais benéfica), intervenção mínima, fragmentariedade e culpabilidade.',
            'Crime: fato típico + antijurídico + culpável; dolo (art. 18, I) e culpa (art. 18, II); tentativa, desistência voluntária, arrependimento eficaz e ato infalível.',
            'Aplicação da lei penal: territorialidade temperada (art. 5º), extraterritorialidade; tempo = teoria da atividade (momento da ação/omissão, art. 4º); lugar = teoria da ubiquidade (ação ou resultado, art. 6º); contagem inclui o dia do começo.',
            'Crimes contra a pessoa: homicídio (simples, qualificado, privilegiado), lesão corporal (leve, grave, gravíssima, seguida de morte), abandono de incapaz, honra e liberdade pessoal.',
            'Patrimônio: furto (art. 155), roubo (art. 157), extorsão, estelionato e receptação; dignidade sexual; administração pública.',
            'Leis especiais: drogas (Lei 11.343/2006: art. 28 × art. 33), Maria da Penha (11.340/2006, com violência vicária e monitoração eletrônica — Leis 15.384 e 15.383/2026), ECA (8.069/1990), organizações criminosas (12.850/2013, alterada pelas Leis 15.245/2025 e 15.358/2026), desarmamento (10.826/2003), racismo (7.716/1989), abuso de autoridade (13.869/2019), tortura (9.455/1997, com a modalidade doméstica da Lei 15.410/2026), trânsito (9.503/1997), crimes ambientais (9.605/1998), violência contra criança/adolescente (14.344/2022), Juventude (12.852/2013).',
        ],
        'como_cai': 'Casos hipotéticos e distinções finas entre tipos penais, causas de aumento, ação penal e entendimentos do STJ/STF. Leia a lei seca e faça questões.',
        'keywords': 'legalidade · dolo/culpa · tentativa · lesão corporal · furto/roubo · drogas · Maria da Penha · ECA · organizações criminosas · desarmamento',
    },
    'Noções de Direito Processual Penal': {
        'essencial': [
            'Aplicação da lei processual: tempus regit actum; territorialidade; imunidades; princípios do processo penal.',
            'Inquérito policial: inquisitivo, escrito, sigiloso (acesso da defesa aos autos já documentados), discricionário e oficioso; instauração de ofício, requisição ou representação; indiciamento e relatório.',
            'Prova: livre admissão de provas lícitas; provas ilícitas e derivadas; cadeia de custódia (arts. 158-A a 158-F); reconhecimento de pessoas (art. 226); busca e apreensão.',
            'Prisões: em flagrante (arts. 301 a 310), preventiva (requisitos do art. 312 e prazo), temporária (Lei 7.960/1989) e liberdade provisória; audiência de custódia.',
            'Medidas cautelares diversas da prisão (art. 319) e proporcionalidade.',
            'Juizados Especiais Criminais (Lei 9.099/1995): infrações de menor potencial ofensivo (pena máxima não superior a 2 anos), termo circunstanciado, transação penal e suspensão condicional do processo.',
            'Lei 12.830/2013: investigação criminal pelo delegado de polícia e atribuições.',
        ],
        'como_cai': 'Casos sobre arquivamento, reconhecimento de pessoas, cadeia de custódia, prisão temporária, medidas cautelares e JECRIM; jurisprudência do STJ.',
        'keywords': 'inquérito policial · arquivamento · prova · reconhecimento · cadeia de custódia · flagrante · preventiva · temporária · cautelares · JECRIM',
    },
    'Direitos Humanos': {
        'essencial': [
            'Teoria geral: dignidade da pessoa humana como fundamento; universalidade, indivisibilidade, interdependência e progressividade; dimensões/gerações dos direitos.',
            'Sistema global (ONU): Declaração Universal (1948), Pactos de 1966 e órgãos convencionais; sistema interamericano (Convenção Americana de 1969, Comissão e Corte IDH).',
            'DH na CF/1988: art. 5º, §§ 2º a 4º; tratados aprovados por 3/5 em dois turnos equivalem a emenda constitucional (EC 45/2004); controle de convencionalidade.',
            'Segurança pública e DH: uso proporcional da força (princípios da ONU), prevenção à tortura (inclusive a violência doméstica incluída pela Lei 15.410/2026), direitos da pessoa presa e atuação policial; EC 142/2026 (Susp, polícias penais e municipais, corregedorias e ouvidorias).',
            'Grupos vulneráveis: mulheres, idosos, crianças/adolescentes, povos indígenas e comunidades tradicionais, PcD, LGBTQIA+ e refugiados.',
            'PNDH-3 (Decreto 7.037/2009) e Política Nacional de Direitos Humanos; educação em DH.',
        ],
        'como_cai': 'Teoria geral, tratados e controle de convencionalidade, sistemas de proteção e uso da força. Conecte com casos policiais e com a redação.',
        'keywords': 'dignidade · universalidade · ONU · Pacto de San José · Corte IDH · art. 5º §3º · controle de convencionalidade · uso da força · PNDH-3',
    },
    'Legislação Especial': {
        'essencial': [
            'Lei Estadual 3.461/2019: Estatuto dos servidores da Polícia Civil do TO — provimento, cargos e carreiras, direitos, deveres e regime disciplinar.',
            'Lei Federal 14.735/2023 (LONPC): organização das polícias civis, princípios, carreiras, atribuições, corregedoria e formação.',
            'Lei Estadual 4.653/2025: adapta o TO à LONPC; extingue agente e escrivão de polícia e aproveita seus ocupantes como Oficial Investigador (mesmas classes/referências), reorganiza o quadro permanente e fixa subsídios.',
            'Leia a Lei 4.653/2025 junto com a Lei 3.461/2019: ela altera dispositivos do Estatuto e de outras leis estaduais.',
            'Pontos de prova: nomenclatura e requisitos do cargo, competências, regime disciplinar, quadro permanente e regras de transição.',
        ],
        'como_cai': 'Questões literais sobre as leis estaduais e a LONPC, além de pegadinhas de vigência/alterações. Priorize a leitura da lei seca.',
        'keywords': 'Lei 3.461/2019 · LONPC 14.735/2023 · Lei 4.653/2025 · Oficial Investigador · Estatuto · carreira · regime disciplinar',
    },
    'História e Geografia do Tocantins': {
        'essencial': [
            'Formação: movimento separatista do norte de Goiás; criação do Estado do Tocantins pela CF/1988 (ADCT); instalação em 1989 e capital Palmas.',
            'Território: localização, limites, divisão política e regiões; Cerrado como vegetação predominante; clima tropical; relevo e bacias hidrográficas (Araguaia-Tocantins).',
            'População e economia: migração e urbanização; agropecuária empresarial, MATOPIBA, extrativismo, indústria e matriz energética.',
            'Sociedade e ambiente: povos indígenas, comunidades quilombolas, patrimônio histórico-cultural, unidades de conservação (Jalapão, Cantão etc.) e questão ambiental.',
            'BR-153 (Belém-Brasília): integrou o norte de Goiás e impulsionou transformações socioeconômicas da região.',
            'Atualidades: acompanhe notícias oficiais do Governo do TO, ALETO, Naturatins e imprensa pública.',
        ],
        'como_cai': 'Questões factuais e de interpretação sobre criação do Estado, aspectos físicos, MATOPIBA/agropecuária, BR-153, cadeias produtivas, unidades de conservação e atualidades.',
        'keywords': 'movimento separatista · criação do Estado · Palmas · Cerrado · Araguaia-Tocantins · MATOPIBA · BR-153 · Jalapão · quilombolas',
    },
}
json.dump({'meta': {'aviso': 'Resumos essenciais elaborados pela equipe como orientação de estudo (28/12/2026). Não substituem a lei seca, o edital nem os materiais indicados; confira sempre a fonte oficial.'},
           'resumos': R}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Resumos gerados:', len(R))
