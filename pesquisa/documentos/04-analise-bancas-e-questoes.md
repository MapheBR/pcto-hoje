# Documento 4 — Análise de Bancas e Questões

**Banca:** Cebraspe — Centro Brasileiro de Pesquisa em Avaliação e Seleção e de Promoção de Eventos.
**Cargo-alvo:** Oficial Investigador de Polícia Civil — PC/TO (Edital nº 1, 2026/2027).
**Data de referência:** 28/12/2026.

---

## 1. Sumário executivo

1. O Cebraspe é a banca contratada para o certame (Edital, item 1.1; Contrato nº 2555/2026 publicado no DOE-TO nº 7.210, de 23/12/2026).
2. O edital cita o "Método Cespe" (item 1.1.1), mas a prova objetiva do PCTO **não é certo/errado**: é **múltipla escolha A–E**, 80 questões, uma única correta (item 8.2, p. 24).
3. O Cebraspe **não adota um único formato** em concursos policiais recentes. Foram localizadas provas oficiais de 2021–2026 com:
   - **múltipla escolha A–E:** PC-MA 2026 (Oficial Investigador, 100 questões), PC-CE 2025 (Delegado, 100 questões), CBM-TO 2022 (Oficial/Bombeiro, 50 questões);
   - **certo/errado:** PC-AL 2026 (Agente/Escrivão), PC-DF 2026 (Delegado), PF 2025 (cargo 2).
   Portanto, **não se deve presumir C/E** para o PCTO: vale o item 8.2 do edital (A–E).
4. A prova PC-MA 2026 — Oficial Investigador é o análogo mais próximo: mesmo cargo, mesma banca, mesmo formato A–E, aplicada em 06/12/2026. Foram extraídas **100 questões com gabaritos oficiais preliminares** e classificadas para a matriz do PCTO.
5. Na amostra PC-MA 2026 (100 questões; 81 em escopo após excluir 19 fora do edital PCTO), as disciplinas com maior presença foram **Informática (12), Direito Penal (16, incluindo leis penais especiais), Língua Portuguesa (10), Direito Processual Penal (9), Direito Constitucional (7)**. O edital PCTO, porém, atribui **17 questões à Informática** (21,25%) e apenas 5 a Direito Penal — a estratégia deve seguir os pesos do PCTO, usando a PC-MA como referência de estilo, não como espelho de distribuição.
6. Não foi possível confirmar, em fontes oficiais, a banca, o edital ou provas do concurso anterior da PC-TO (2014). A notícia oficial do Governo do TO apenas afirma que o último concurso foi em 2014.

---

## 2. Perfil do Cebraspe e implicações

### 2.1 Características observadas nas provas oficiais baixadas
- **Comandos diretos e casos hipotéticos:** muitas questões começam com "A respeito de...", "Considerando a situação hipotética..." e cobram a **única opção correta** (A–E) ou o julgamento de itens (C/E, quando o formato é nesse padrão).
- **Letra de lei + jurisprudência:** nas provas A–E, é comum haver uma alternativa correta pela literalidade da lei e alternativas com detalhes trocados; em Direito, há forte presença de entendimento do STF/STJ (ex.: PC-MA 2026, Q55, Q60, Q61, Q74).
- **Textos longos e interpretação:** Língua Portuguesa trouxe texto-base + questões de compreensão, coesão, reescrita e redação oficial (PC-MA 2026, Q1–Q10).
- **Interdisciplinaridade e aplicação policial:** Informática cobrou Linux, IPv6, firewall, forense, LGPD, machine learning e Bitcoin (PC-MA 2026, Q11–Q22), indo além do "Office básico".
- **Prova discursiva:** tema atual/profissional (ex.: câmeras corporais na PC-MA 2026; proteção de idosos contra fraudes digitais na PC-AL 2026), com padrão de resposta que lista **aspectos delimitados** que o texto deve abordar.
- **Formato da discursiva varia:** na PC-MA 2026, até 20 pontos (1 ponto de apresentação/estrutura) e extensão máxima própria; no PCTO, a discursiva é **redação de até 15 linhas, 20 pontos**, com fórmula própria `NPD = NC − (4×NE÷TL)`. Não importar regras de outros editais.

### 2.2 Alerta: "Método Cespe" ≠ prova C/E
O item 1.1.1 do edital menciona o Método Cespe como método detido pelo Cebraspe. Isso **não** define o formato das questões. O item 8.2 estabelece expressamente: "As questões da prova objetiva serão do tipo múltipla escolha, com cinco opções (A, B, C, D e E), havendo uma única resposta correta". Logo:
- treinar apenas C/E é insuficiente e pode gerar vício de formato;
- a maior parte das provas Cebraspe usadas em análise deve ser de **múltipla escolha A–E** (ou mista), como a PC-MA 2026 e a PC-CE 2025;
- provas C/E do Cebraspe ainda são úteis para conteúdo e pegadinhas de literalidade, mas não para treinar o formato de resposta.

---

## 3. Catálogo de provas oficiais e evidências baixadas

Arquivos em `pesquisa/fontes-primarias/provas/`. URLs completas em `pesquisa/dados/bancas_manifest_downloads.json`.

| ID | Certame | Ano | Cargo | Formato objetiva | Nº questões (aprox.) | Discursiva | Uso nesta pesquisa |
|---|---|---:|---|---|---:|---|---|
| PC-MA 2026 | Polícia Civil do Maranhão (Cebraspe) | 2026 | **Oficial Investigador de Polícia** | **A–E (5 opções)** | 100 (45 G1 + 55 G2) | Sim (tema: câmeras corporais) | **Base principal de incidência** (100 questões extraídas e gabaritadas) |
| PC-CE 2025 | Polícia Civil do Ceará (Cebraspe/AESP) | 2025 | Delegado de Polícia Civil | A–E | 100 | Sim (prova com questões discursivas) | Catálogo; referência de estilo A–E (cargo distinto) |
| CBM-TO 2022 | Corpo de Bombeiros Militar do TO (Cebraspe) | 2022 | Oficial/Bombeiro (cargo 1) | A–E | 50 | Sim | Catálogo; prova do mesmo estado (não é PC-TO) |
| PC-AL 2026 | Polícia Civil de Alagoas (Cebraspe) | 2026 | Agente/Escrivão | C/E | 50 itens básicos + específicos por cargo | Sim (tema: fraudes digitais contra idosos) | Catálogo; exemplo de formato C/E |
| PC-DF 2026 | Polícia Civil do DF (Cebraspe) | 2026 | Delegado de Polícia | C/E | Itens C/E (não conferido o total) | Sim | Catálogo; exemplo de formato C/E |
| PF 2025 | Polícia Federal (Cebraspe) | 2025 | Cargo 2 (Perito Criminal – Contábil-Financeira) | C/E | Itens C/E – específicos do cargo 2 (não conferido o total) | Sim | Catálogo; referência de discursiva/Contabilidade |
| PC-TO 2026 | PC/TO (Cebraspe) | 2026 | Delegado; Perito Oficial | A–E / própria | Editais baixados | Sim | **Apenas contexto**; não usar conteúdo de outros cargos no plano do Oficial Investigador |

**Editais e provas de referência (URLs oficiais):**
- PC-MA 2026 (Investigador): página do evento `https://www.cebraspe.org.br/concursos/pc_ma_26_investigador`; arquivos no CDN `https://cdn.cebraspe.org.br/concursos/pc_ma_26_investigador/arquivos/...`.
- PC-CE 2025 (Delegado): `https://www.cebraspe.org.br/concursos/pc_ce_25_delegado`.
- PC-AL 2026: `https://www.cebraspe.org.br/concursos/pc_al_26`.
- PC-DF 2026 (Delegado): `https://www.cebraspe.org.br/concursos/pc_df_26_delegado`.
- PF 2025: `https://www.cebraspe.org.br/concursos/pf_25`.
- CBM-TO 2022: `https://www.cebraspe.org.br/concursos/cbm_to_22`.
- PC-TO 2026 (Delegado): `https://www.cebraspe.org.br/concursos/pc_to_26_delegado`; (Perito): `https://www.cebraspe.org.br/concursos/pc_to_26_perito`.

**Observações de integridade:** todos os PDFs baixados foram abertos com PyMuPDF e tiveram texto extraído; os tamanhos e hashes SHA-256 dos arquivos baixados estão em `bancas_manifest_downloads.json`. Para a PC-MA 2026, os gabaritos utilizados são os **preliminares oficiais** divulgados pelo Cebraspe (não havia gabarito definitivo publicado até 28/12/2026).

---

## 4. Prova discursiva — padrões observados

Materiais oficiais baixados: provas discursivas e padrões de resposta da PC-MA 2026 (Investigador), PC-AL 2026 (Agente), PC-CE 2025 (Delegado), PC-DF 2026 (Delegado), PF 2025 (cargo 2), CBM-TO 2022/2021 e UFMS/FUB/SEDUC-AL (padrões de resposta usados como amostra de estilo).

**Constatações:**
1. **Tema atual e ligado à atividade policial/segurança pública:** PC-MA 2026 — câmeras corporais na atividade policial civil (a partir de notícia sobre decisão judicial do MA); PC-AL 2026 — proteção da pessoa idosa contra fraudes virtuais; PC-DF 2026 — CPI e poderes investigativos; PC-CE 2025 — questões discursivas com casos concretos.
2. **Padrão de resposta por aspectos:** o padrão do Cebraspe normalmente diz "espera-se que o candidato aborde o tema e os aspectos delimitados", detalhando o que pode ser mencionado em cada aspecto (ex.: PC-MA 2026: primeiro aspecto sobre a versão oficial dos fatos depender da palavra dos envolvidos; segundo sobre o uso de câmeras corporais para transparência/prova).
3. **Avaliação de conteúdo + apresentação:** em provas de 20 pontos, o edital do Cebraspe costuma reservar até 1,00 ponto para apresentação/estrutura (legibilidade, margens, parágrafos). **No PCTO, a regra é diferente:** a nota é `NPD = NC − (4 × NE ÷ TL)`, com NC até 20 pontos e penalização por erros de escrita; a apresentação formal impacta indiretamente a legibilidade e a contagem de erros. Vale o edital PCTO, não o padrão de outro concurso.
4. **Extensão:** os editais variam (ex.: PC-MA 2026 tem extensão máxima própria; PCTO: máximo de 15 linhas). Treinar dentro do limite de 15 linhas é obrigatório para o PCTO.
5. **Temas potenciais para treino (hipóteses de treino, não previsão):** uso proporcional da força e direitos humanos; câmeras corporais e transparência; cadeia de custódia e prova digital; violência doméstica e medidas protetivas; crimes cibernéticos e proteção de dados; segurança pública na CF/1988; atuação do Oficial Investigador e investigação patrimonial; combate ao racismo e à injúria racial; proteção de grupos vulneráveis; ética e investigação social.

**Limitação:** não há padrão oficial do PCTO para a discursiva até 28/12/2026 (será divulgado após a prova — Anexo I prevê 27/04/2027). A análise baseia-se em padrões de outros certames do Cebraspe.

---

## 5. Incidência de assuntos — base PC-MA 2026 (Oficial Investigador)

### 5.1 Base e método
- **Fonte:** prova objetiva oficial PC-MA 2026 — Oficial Investigador (Cebraspe, aplicação 06/12/2026), com 100 questões A–E; gabaritos preliminares oficiais (arquivos `banca_pcma26_investigador_*`).
- **Extração:** 100/100 questões extraídas com enunciado, opções A–E e gabarito (script `pesquisa/scripts/questoes_extrair_pcma.py`; CSV `pesquisa/dados/questoes_mapeadas.csv`; JSON classificado `pcma26_questoes_classificadas.json`).
- **Classificação:** leitura dos comandos e classificação curada de cada questão para a matriz do edital PCTO (script `incidencia_analise.py`). Cada questão recebeu `disciplina_pcto`, `assunto_pcto`, `subtopico_pcto` e `escopo` (`direto`, `analogo` ou `fora`).
- **Escopo:** 81 questões em escopo (80 `direto` + 1 `analogo` — Linux), 19 questões fora do edital PCTO (Administração/orçamento 4; História/Geografia do MA 3; lei estadual do MA 1; Lei 4.878/1965 1; ordem social 1; Lei 9.296/1996 1; Medicina Legal 5; Criminologia 3).
- **Estatística:** frequências com IC95% de Wilson; comparação com o peso oficial do PCTO; índice de prioridade:
  `IP = 0,50 × peso_edital_norm + 0,35 × incidência_histórica_norm + 0,15 × custo_relativo_norm`
  - `peso_edital_norm` = (questões da disciplina / 80) ÷ maior peso (17/80);
  - `incidência_histórica_norm` = participação na PC-MA em escopo ÷ maior participação (16/81 = 19,75%);
  - `custo_relativo_norm` = custo de estudo declarado (1–5) ÷ 5, por julgamento explícito (disciplinas mais extensas/abstratas recebem 5).
- **Natureza dos dados:** amostra **não probabilística** de uma única prova, de outro estado e cargo equivalente. IC95% de Wilson descreve incerteza amostral sob hipótese de amostragem aleatória; **não** é intervalo de confiança sobre a prova futura do PCTO.

### 5.2 Distribuição por seção na prova PC-MA 2026 (100 questões)

| Seção PC-MA | Questões |
|---|---:|
| Língua Portuguesa | 10 |
| Informática | 12 |
| Raciocínio Lógico | 6 |
| Contabilidade | 6 |
| Estatística | 4 |
| Administração | 4 |
| Legislação e Conhecimentos Regionais / Históricos e Geográficos | 3 |
| Direito Penal | 10 |
| Direito Processual Penal | 8 |
| Direito Administrativo | 8 |
| Direito Constitucional | 8 |
| Legislação Especial | 8 |
| Direitos Humanos | 5 |
| Medicina Legal | 5 |
| Criminologia | 3 |
| **Total** | **100** |

### 5.3 Ranking por disciplina PCTO (n = 81 em escopo)

| Rank | Faixa | Disciplina | Peso PCTO (Q / %) | PC-MA (Q) | Incidência PC-MA (%) | IC95% Wilson (%) | Custo (1–5) | IP preliminar |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | P1 | Informática | 17 / 21,25% | 12 | 14,81% | 8,7–24,1 | 5 | 0,912 |
| 2 | P1 | Noções de Direito Penal | 5 / 6,25% | 16 | 19,75% | 12,5–29,7 | 5 | 0,647 |
| 3 | P1 | Língua Portuguesa | 10 / 12,50% | 10 | 12,35% | 6,8–21,3 | 4 | 0,633 |
| 4 | P1 | Matemática e Raciocínio Lógico | 10 / 12,50% | 6 | 7,41% | 3,4–15,2 | 4 | 0,545 |
| 5 | P2 | Noções de Direito Processual Penal | 5 / 6,25% | 9 | 11,11% | 6,0–19,8 | 4 | 0,464 |
| 6 | P2 | Contabilidade Geral | 5 / 6,25% | 6 | 7,41% | 3,4–15,2 | 5 | 0,428 |
| 7 | P2 | Noções de Direito Constitucional | 5 / 6,25% | 7 | 8,64% | 4,2–16,8 | 4 | 0,420 |
| 8 | P2 | Estatística | 5 / 6,25% | 4 | 4,94% | 1,9–12,0 | 5 | 0,385 |
| 9 | P3 | Noções de Direito Administrativo | 5 / 6,25% | 5 | 6,17% | 2,7–13,7 | 4 | 0,376 |
| 10 | P3 | Direitos Humanos | 5 / 6,25% | 5 | 6,17% | 2,7–13,7 | 3 | 0,346 |
| 11 | P3 | Legislação Especial | 4 / 5,00% | 1 | 1,23% | 0,2–6,7 | 3 | 0,230 |
| 12 | P3 | História e Geografia do Tocantins | 4 / 5,00% | 0 | 0,00% | 0,0–4,5 | 3 | 0,208 |

Arquivo: `pesquisa/dados/incidencia_por_disciplina.csv`.

**Leitura dos dados:**
- **Informática** lidera com folga: maior peso no edital (17/80) e 12 questões na prova análoga (14,81%).
- **Direito Penal** aparece em 2º no IP por causa da alta incidência PC-MA (16/81, incluindo 6 leis especiais remapeadas), mas no edital PCTO tem apenas 5 questões nominais — o edital lista 20 blocos de leis penais especiais dentro de Penal. Studying Penal é indispensável, mas o tempo deve ser proporcional ao peso oficial e à extensão.
- **Língua Portuguesa** e **Matemática/RL** têm peso de 10 questões cada e incidência compatível (12,35% e 7,41%).
- **História/Geografia do TO** não teve questão correspondente na PC-MA (as 3 questões regionais eram do MA); a incidência histórica não é mensurável com esta base — prioridade vem do edital (4 questões) e do custo baixo.
- **Legislação Especial** (leis do TO) teve 1 questão remapeada (LONPC, Q65); as leis estaduais do MA foram excluídas por não serem exigidas no PCTO.

### 5.4 Assuntos com ≥ 2 questões na PC-MA (81 em escopo)

| Disciplina | Assunto PCTO | n | % dentro da disciplina | IC95% Wilson (%) |
|---|---|---:|---:|---:|
| Direito Penal | Crimes contra a pessoa | 4 | 25,0% | 10,2–49,9 |
| Língua Portuguesa | Correspondência oficial (MRPR) | 3 | 30,0% | 10,4–60,3 |
| Estatística | Probabilidade | 2 | 50,0% | 15,0–85,0 |
| Estatística | Técnicas de amostragem | 2 | 50,0% | 15,0–85,0 |
| Direito Constitucional | Direitos e garantias fundamentais | 2 | 28,6% | 8,2–64,1 |
| Direito Penal | Crimes contra a administração pública | 2 | 12,5% | 3,5–36,0 |
| Direito Penal | Crimes contra o patrimônio | 2 | 12,5% | 3,5–36,0 |
| Direito Processual Penal | Prova | 2 | 22,2% | 6,3–54,7 |

Arquivo completo: `pesquisa/dados/incidencia_por_assunto.csv`. A maioria dos assuntos teve 1 questão apenas (n muito pequeno para ranking fino por tópico).

### 5.5 Limitações da incidência
1. **Uma única prova** (PC-MA 2026), de outro estado; não há garantia de que o Cebraspe repita a mesma distribuição no PCTO.
2. **n = 81** em escopo; por disciplina, n varia de 0 a 16 — intervalos de confiança largos.
3. **Classificação curada** sujeita a julgamento em questões ambíguas (ex.: Q11 Linux como análogo; Q65 LONPC remapeada para Legislação Especial; Q87 classificada em CPP, embora envolva também Penal).
4. **Gabaritos preliminares:** a PC-MA 2026 usou gabaritos preliminares; pode haver alterações após recursos (não verificadas até 28/12/2026).
5. **PC-TO 2014 não obtido:** não foi possível incorporar a prova do concurso anterior da PC-TO.
6. **Custo relativo é julgamento declarado**, não medido empiricamente; influencia apenas 15% do IP.

---

## 6. Implicações práticas para o plano de estudos

1. **Treinar no formato A–E**, com 5 alternativas e uma correta; usar PC-MA 2026 e PC-CE 2025 como referências de estilo A–E, e provas C/E apenas para conteúdo.
2. **Prioridade de alocação:** Informática (maior peso), Língua Portuguesa e Matemática/RL (10 questões cada), Direito Penal (alta incidência e muitos blocos legais). Em seguida, CPP, Contabilidade, Direito Constitucional e Estatística. Não abandonar Direito Administrativo, Direitos Humanos, Legislação Especial e História/Geografia do TO.
3. **Informática além do básico:** incluir redes (IPv6, DNS, HTTP/HTTPS, e-mail), segurança (criptografia, hash, malware), evidências digitais, OSINT, IA, criptoativos e legislação (Marco Civil, LGPD, Lei 12.737/2012, Budapeste). É o maior peso e o conteúdo mais específico.
4. **Redação:** treinar semanalmente dentro de 15 linhas, com foco em tema atual/policial, estrutura dissertativa, aspectos delimitados e norma culta; simular a fórmula `NPD = NC − (4×NE÷TL)` e revisar erros.
5. **Questões:** resolver questões reais Cebraspe (PC-MA 2026 como banco inicial), registrar gabarito e origem; nunca usar questões geradas como se oficiais.
6. **Legislação:** estudar pelo texto oficial compilado (Planalto/ALETO) e checar alterações recentes; a PC-MA 2026 cobrou jurisprudência e detalhes legais.
7. **Banca:** não há padrão único; o edital PCTO prevalece. A prova discursiva e a objetiva podem trazer surpresas de formato/tema; o treino deve ser adaptável.

---

## 7. Lacunas e próximos passos de pesquisa

- Confirmar banca, edital e provas do concurso PC-TO 2014 (busca oficial não localizada até 28/12/2026).
- Acompanhar gabaritos definitivos da PC-MA 2026 (se publicados) e reexecutar a extração para atualizar respostas.
- Se houver prova Cebraspe 2026/2027 de outro cargo policial com A–E, incorporar ao catálogo.
- Acompanhar comunicados do PCTO (retificações, edital de locais, padrão de resposta da discursiva) e atualizar a análise.
- Ampliar a classificação por tópicos com revisão manual de 100% das questões (já classificada por disciplina/assunto; subtópicos foram derivados dos comandos).

---

## 8. Fontes e arquivos

- **F01** Edital PCTO (Cebraspe, 68 pp.).
- **F02** API Cebraspe `pc_to_26_oficial`.
- **F10** DOE-TO nº 7.210, de 23/12/2026 (Contrato nº 2555/2026).
- **Eventos e arquivos oficiais Cebraspe:** `pesquisa/dados/bancas_manifest_downloads.json`; textos em `pesquisa/dados/bancas_eventos_resumo.txt`.
- **Provas PC-MA 2026:** `pesquisa/fontes-primarias/provas/banca_pcma26_investigador_*`; questões em `pesquisa/dados/pcma26_questoes_classificadas.json`; CSV `pesquisa/dados/questoes_mapeadas.csv`.
- **Outras provas:** `banca_pcce25_delegado_*`, `banca_pcal26_*`, `banca_pcdf26_*`, `banca_pf25_*`, `banca_cbmto22_*` (mesmo diretório).
- **Padrões de resposta:** `pesquisa/dados/metodologia_padroes/` e `banca_pc*_padrao_disc.pdf`.
- **Scripts:** `questoes_extrair_pcma.py`, `incidencia_analise.py`, `resumir_provas_baixadas.py`.
- **Limitação:** dados de PC-MA 2026 extraídos de PDFs oficiais; a classificação PCTO é curada pela equipe (não é classificação oficial do Cebraspe).
