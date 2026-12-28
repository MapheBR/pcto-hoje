# -*- coding: utf-8 -*-
"""Gera pesquisa/dados/autorais_pcto_questoes.json — 24 questões AUTORAIS (identificadas),
com gabarito comentado, para reforçar Legislação Especial, Estatística e Informática.
Não são questões oficiais do Cebraspe; foram elaboradas pela equipe com base na lei seca/edital.
"""
import json
import os

OUT = 'pesquisa/dados/autorais_pcto_questoes.json'
Q = []


def add(disciplina, assunto, sub, comando, A, B, C, D, E, gab, comentario):
    Q.append({
        'grupo': 0, 'numero': len(Q) + 1, 'secao': 'Autoral PCTO',
        'disciplina_pcto': disciplina, 'assunto_pcto': assunto, 'subtopico_pcto': sub,
        'escopo': 'autoral', 'justificativa_classificacao': 'Questão autoral PCTO — elaborada pela equipe; NÃO é questão oficial do Cebraspe. Gabarito comentado.',
        'comando': comando, 'opcoes': {'A': A, 'B': B, 'C': C, 'D': D, 'E': E}, 'gabarito': gab,
        'comentario': comentario,
    })


# ---------------- Legislação Especial (10) ----------------
add('Legislação Especial', 'Lei Federal 14.735/2023 — LONPC', 'Direção das polícias civis',
    'De acordo com a Lei nº 14.735/2023 (Lei Orgânica Nacional das Polícias Civis), as polícias civis são dirigidas por:',
    'delegado de polícia em atividade e de classe mais elevada, nomeado pelos governadores dos Estados e do Distrito Federal',
    'oficial investigador de polícia mais antigo da carreira, eleito pelos seus pares',
    'secretário de segurança pública do respectivo ente federativo',
    'corregedor-geral da polícia civil, indicado pelo Ministério Público',
    'chefe de polícia civil escolhido pelo Conselho Nacional de Justiça',
    'A', 'Lei 14.735/2023, art. 1º: as polícias civis são dirigidas por delegado de polícia em atividade e de classe mais elevada nomeado pelos governadores dos Estados e do Distrito Federal.')
add('Legislação Especial', 'Lei Federal 14.735/2023 — LONPC', 'Princípios institucionais básicos',
    'Entre os princípios institucionais básicos da polícia civil previstos na Lei nº 14.735/2023 está:',
    'a busca da verdade real e o livre convencimento técnico-jurídico do delegado de polícia',
    'a subordinação funcional do delegado de polícia ao Ministério Público',
    'a publicidade irrestrita de todas as diligências investigativas',
    'a vedação à participação e à interação comunitária',
    'a prevalência da hierarquia sobre a legalidade, ainda que contrária à lei',
    'A', 'Lei 14.735/2023, art. 4º, VII e VIII: são princípios institucionais básicos, entre outros, a busca da verdade real e o livre convencimento técnico-jurídico do delegado de polícia.')
add('Legislação Especial', 'Lei Federal 14.735/2023 — LONPC', 'Requisito do cargo de oficial investigador',
    'Para ingresso no cargo de oficial investigador de polícia, a Lei nº 14.735/2023 exige:',
    'curso de bacharelado em Direito e 3 anos de atividade jurídica',
    'diploma de ensino superior completo, em nível de graduação, em qualquer área reconhecido pelo Ministério da Educação',
    'apenas ensino médio completo e CNH categoria B',
    'diploma de graduação em área específica definida em edital, vedada qualquer outra formação',
    'aprovação em concurso de títulos, dispensado o concurso de provas',
    'B', 'Lei 14.735/2023, art. 20, § 1º: para oficial investigador de polícia exige-se diploma de ensino superior completo, em nível de graduação, em qualquer área, reconhecido pelo MEC.')
add('Legislação Especial', 'Lei Federal 14.735/2023 — LONPC', 'Atribuições do oficial investigador',
    'Sobre as atribuições do oficial investigador de polícia, a Lei nº 14.735/2023 estabelece que ele exerce atribuições apuratórias, cartorárias, procedimentais, de obtenção de dados, de operações de inteligência e de execução de ações investigativas:',
    'com independência absoluta em relação ao delegado de polícia',
    'sob determinação ou coordenação do delegado de polícia, assegurada atuação técnica e científica nos limites de suas atribuições',
    'somente após autorização judicial caso a caso para qualquer diligência',
    'exclusivamente em substituição ao delegado de polícia',
    'apenas em investigações de crimes cibernéticos',
    'B', 'Lei 14.735/2023, art. 27: o oficial investigador exerce tais atribuições sob determinação ou coordenação do delegado de polícia, assegurada atuação técnica e científica nos limites de suas atribuições.')
add('Legislação Especial', 'Lei Federal 14.735/2023 — LONPC', 'Laudo investigativo e peças procedimentais',
    'Segundo a Lei nº 14.735/2023, o laudo investigativo e as demais peças procedimentais elaborados pelo oficial investigador de polícia devem ser encaminhados:',
    'diretamente ao juiz da causa', 'diretamente ao Ministério Público',
    'ao delegado de polícia para apreciação', 'ao corregedor-geral, para homologação',
    'à autoridade administrativa do Sistema Único de Segurança Pública',
    'C', 'Lei 14.735/2023, art. 27, parágrafo único: os laudos e peças procedimentais devem ser encaminhados ao delegado de polícia para apreciação.')
add('Legislação Especial', 'Lei Estadual 4.653/2025 — adaptação à LONPC', 'Extinção de cargos e aproveitamento',
    'A Lei Estadual nº 4.653/2025, ao adaptar o Tocantins à LONPC, extinguiu os cargos de agente de polícia e escrivão de polícia e determinou que seus atuais ocupantes:',
    'fossem exonerados automaticamente',
    'fossem aproveitados no cargo de oficial investigador de polícia, mantidas as respectivas classes e referências',
    'migrassem obrigatoriamente para o cargo de perito oficial',
    'retornassem ao cargo de origem na administração geral',
    'permanecessem nos cargos extintos até a aposentadoria, sem aproveitamento',
    'B', 'Lei Estadual 4.653/2025, art. 2º, § 1º: os atuais ocupantes dos cargos extintos são aproveitados no cargo de oficial investigador de polícia, mantidas as respectivas classes e referências.')
add('Legislação Especial', 'Lei Estadual 4.653/2025 — adaptação à LONPC', 'Aposentados e pensionistas',
    'Em relação aos policiais civis aposentados e aos pensionistas vinculados aos cargos extintos pela Lei Estadual nº 4.653/2025, a lei assegura:',
    'perda da paridade remuneratória',
    'preservação dos direitos previdenciários, com paridade com o cargo de oficial investigador de polícia',
    'migração obrigatória para o cargo de delegado de polícia',
    'extinção dos proventos',
    'apenas a manutenção do nome antigo do cargo, sem paridade',
    'B', 'Lei Estadual 4.653/2025, art. 2º, §§ 2º e 3º: ficam preservados os direitos previdenciários, com paridade com o cargo de oficial investigador de polícia, renomeando-se a nomenclatura do cargo dos aposentados.')
add('Legislação Especial', 'Lei Estadual 3.461/2019 — Estatuto dos Servidores da Polícia Civil do TO', 'Cargos efetivos da Polícia Civil do TO',
    'Assinale a alternativa que apresenta cargo de provimento efetivo previsto no art. 2º do Estatuto dos Servidores da Polícia Civil do Tocantins (Lei nº 3.461/2019), com a redação dada pela Lei nº 4.653/2025:',
    'Escrivão de polícia', 'Agente de polícia', 'Oficial investigador de polícia',
    'Técnico administrativo do tribunal', 'Delegado de polícia militar',
    'C', 'Após a Lei 4.653/2025, o art. 2º da Lei 3.461/2019 prevê, entre outros, o oficial investigador de polícia; os cargos de agente de polícia e escrivão de polícia foram extintos.')
add('Legislação Especial', 'Lei Estadual 3.461/2019 — Estatuto dos Servidores da Polícia Civil do TO', 'Hierarquia na Polícia Civil do TO',
    'De acordo com a Lei Estadual nº 3.461/2019, a respeito da hierarquia na Polícia Civil do Tocantins, assinale a opção correta:',
    'Entre policiais da mesma categoria, o mais moderno precede o mais antigo.',
    'A hierarquia do cargo prevalece sempre sobre a hierarquia da função.',
    'A classe superior tem precedência hierárquica sobre a classe inferior e, entre policiais da mesma categoria, o mais antigo precede o mais moderno.',
    'A hierarquia administrativa afasta a autonomia funcional prevista em lei.',
    'Nos trabalhos de equipe, os servidores técnico-científicos nunca se subordinam à autoridade policial competente.',
    'C', 'Lei 3.461/2019, art. 4º: a classe superior tem precedência sobre a inferior e, na mesma categoria, o mais antigo precede o mais moderno; a hierarquia da função prevalece sobre a do cargo e não afasta a autonomia funcional prevista em lei.')
add('Legislação Especial', 'Lei Estadual 3.461/2019 — Estatuto dos Servidores da Polícia Civil do TO', 'Exercício de cargo de natureza policial civil',
    'Segundo o Estatuto dos Servidores da Polícia Civil do Tocantins (Lei nº 3.461/2019), com as alterações da Lei nº 4.653/2025, o exercício de cargo de natureza policial civil é privativo:',
    'de qualquer servidor público estadual efetivo',
    'dos servidores que ocupam os cargos de natureza policial civil previstos nos incisos I a V do art. 2º',
    'apenas dos delegados e peritos oficiais',
    'de servidores comissionados indicados pelo Secretário de Segurança Pública',
    'dos bombeiros e policiais militares cedidos ao Estado',
    'B', 'Lei 3.461/2019, art. 3º (com redação da Lei 4.653/2025): o exercício de cargo de natureza policial civil é privativo dos servidores dos incisos I a V do art. 2º (delegado, oficial investigador, agente de necrotomia, papiloscopista e perito oficial).')

# ---------------- Estatística (6) ----------------
add('Estatística', 'Estatística descritiva / análise exploratória', 'Média e mediana',
    'Considere a amostra 4, 6, 8, 10 e 12. A média aritmética e a mediana são, respectivamente:',
    '8 e 8', '8 e 10', '6 e 8', '10 e 8', '8 e 6', 'A',
    'Média = (4+6+8+10+12)/5 = 40/5 = 8. Com os dados ordenados, a mediana é o valor central (3º de 5): 8.')
add('Estatística', 'Estatística descritiva / análise exploratória', 'Variância populacional',
    'Considere a população formada pelos valores 2, 4 e 6. A variância populacional é igual a:',
    '2', '8/3', '4', '8', '16/3', 'B',
    'Média = (2+4+6)/3 = 4. Desvios ao quadrado: (2−4)² + (4−4)² + (6−4)² = 4 + 0 + 4 = 8. Variância populacional = 8/3 ≈ 2,67.')
add('Estatística', 'Probabilidade', 'Probabilidade da soma de dois dados',
    'Dois dados honestos de seis faces são lançados simultaneamente. A probabilidade de a soma dos resultados ser igual a 7 é:',
    '1/6', '1/12', '5/36', '7/36', '1/3', 'A',
    'Casos favoráveis: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) = 6 casos em 36 possíveis. P = 6/36 = 1/6.')
add('Estatística', 'Probabilidade', 'Independência de eventos',
    'Sejam A e B dois eventos independentes, com P(A) = 0,5 e P(B) = 0,4. A probabilidade P(A ∩ B) é:',
    '0,1', '0,2', '0,4', '0,5', '0,9', 'B',
    'Se A e B são independentes, P(A ∩ B) = P(A) × P(B) = 0,5 × 0,4 = 0,2.')
add('Estatística', 'Técnicas de amostragem', 'Amostragem estratificada',
    'Um órgão público divide os municípios em três grupos (pequeno, médio e grande porte) e sorteia separadamente uma amostra aleatória de cada grupo. Esse plano de amostragem é denominado:',
    'amostragem aleatória simples', 'amostragem estratificada', 'amostragem sistemática',
    'amostragem por conglomerados', 'amostragem por conveniência', 'B',
    'A população foi dividida em estratos (grupos) e houve sorteio dentro de cada estrato: amostragem estratificada.')
add('Estatística', 'Estatística descritiva / análise exploratória', 'Mediana de dados não ordenados',
    'O conjunto de dados 3, 7, 2, 9, 5 e 8 tem mediana igual a:',
    '5', '6', '7', '7,5', '8', 'B',
    'Ordenando: 2, 3, 5, 7, 8, 9. Com n = 6 (par), a mediana é a média dos dois valores centrais: (5 + 7)/2 = 6.')

# ---------------- Informática (8) ----------------
add('Informática', 'Microsoft 365 (Word, Excel, PowerPoint)', 'Função SOMA',
    'No Microsoft Excel, a fórmula que soma corretamente todos os valores do intervalo A1:A10 é:',
    '=SOMA(A1:A10)', '=SOMA(A1;A10)', '=TOTAL(A1:A10)', '=SOMA(A1#A10)', '=MÉDIA(A1:A10)', 'A',
    'No Excel em português, =SOMA(A1:A10) soma o intervalo; =SOMA(A1;A10) somaria apenas as células A1 e A10; MÉDIA calcula a média.')
add('Informática', 'Microsoft 365 (Word, Excel, PowerPoint)', 'Referência absoluta',
    'No Excel, ao copiar uma fórmula que contém a referência $A$1 para outra célula, essa referência:',
    'permanece apontando para a célula A1', 'passa a apontar para A2', 'passa a apontar para B1',
    'é convertida em texto', 'gera erro de fórmula', 'A',
    'O cifrão fixa coluna e linha ($A$1 = referência absoluta); ao copiar a fórmula, ela continua apontando para A1.')
add('Informática', 'Redes e Internet — conceitos', 'IPv6',
    'Um endereço IPv6 é formado por quantos bits?',
    '32', '64', '128', '256', '48', 'C',
    'IPv4 tem 32 bits; IPv6 tem 128 bits, permitindo um espaço de endereçamento muito maior.')
add('Informática', 'Redes/Internet aplicadas à investigação', 'Porta do HTTPS',
    'O protocolo HTTPS utiliza, por padrão, a porta:',
    '21', '25', '80', '443', '110', 'D',
    'HTTPS usa por padrão a porta 443 (HTTP usa 80; FTP, 21; SMTP, 25; POP3, 110).')
add('Informática', 'Legislação aplicada', 'Controlador e operador',
    'De acordo com a Lei Geral de Proteção de Dados Pessoais (LGPD — Lei nº 13.709/2018), o agente que toma as decisões referentes ao tratamento de dados pessoais é denominado:',
    'operador', 'controlador', 'encarregado', 'titular', 'terceiro', 'B',
    'LGPD, art. 5º: controlador é a pessoa natural ou jurídica a quem competem as decisões referentes ao tratamento de dados pessoais; operador realiza o tratamento em nome do controlador.')
add('Informática', 'Segurança da informação', 'Função hash',
    'Em segurança da informação, uma função hash criptográfica é utilizada principalmente para:',
    'criptografar o conteúdo e permitir sua reversão com chave privada',
    'gerar um resumo de tamanho fixo que auxilia na verificação da integridade dos dados',
    'substituir o uso de senhas em todos os sistemas',
    'garantir o anonimato absoluto do usuário',
    'aumentar a velocidade da conexão', 'B',
    'A função hash produz um resumo (digest) de tamanho fixo; qualquer alteração no dado tende a mudar o hash, servindo à verificação de integridade (ex.: SHA-256). Não é criptografia reversível.')
add('Informática', 'Legislação aplicada', 'Neutralidade de rede',
    'A Lei nº 12.965/2014 (Marco Civil da Internet) estabelece como princípio a neutralidade de rede, que significa:',
    'tratamento isonômico dos pacotes de dados, sem distinção por conteúdo, origem, destino ou serviço',
    'bloqueio de qualquer tráfego criptografado',
    'priorização de conteúdos pagos em detrimento dos demais',
    'armazenamento obrigatório de todos os dados em servidores estrangeiros',
    'proibição de guarda de registros de conexão', 'A',
    'Marco Civil, art. 9º: a neutralidade de rede exige tratamento isonômico dos pacotes de dados, sem distinção em razão de conteúdo, origem, destino, serviço ou terminal, ressalvadas as hipóteses técnicas previstas.')
add('Informática', 'Crimes cibernéticos e fraudes', 'Phishing',
    'A prática de enviar mensagens que simulam comunicações legítimas de bancos ou órgãos públicos para induzir o usuário a informar dados pessoais e senhas é conhecida como:',
    'phishing', 'ransomware', 'worm', 'firewall', 'backup', 'A',
    'Phishing é a fraude que usa mensagens falsas (e-mails, SMS, sites) imitando instituições confiáveis para capturar dados; ransomware sequestra dados mediante criptografia; worm é um malware autorreplicante.')

json.dump(Q, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('Questões autorais geradas:', len(Q))
from collections import Counter
print(Counter(x['disciplina_pcto'] for x in Q))
