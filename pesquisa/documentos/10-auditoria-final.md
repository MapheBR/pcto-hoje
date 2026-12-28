# Documento 10 — Auditoria Final

**Projeto:** Central Inteligente de Preparação PCTO — Oficial Investigador de Polícia Civil (PC/TO)
**Data da auditoria:** 28/12/2026
**Documentos auditados:** Documentos 1 a 9 (`pesquisa/documentos/`), dados em `pesquisa/dados/`, fontes em `pesquisa/fontes-primarias/`.
**Veredito:** **APROVADO COM RESSALVAS** — os documentos estão aptos a orientar a preparação e a próxima fase, desde que as ressalvas abaixo sejam lidas e as decisões pendentes sejam tomadas pelo usuário. Nenhum erro crítico ou alto foi identificado nos dados-âncora do edital.

---

## 1. Sumário executivo

1. Foram executadas **26 checagens automáticas** contra o texto oficial do edital e os dados gerados: **26/26 OK** (`pesquisa/scripts/auditoria_checks.py`).
2. Uma amostra de fatos críticos foi conferida manualmente no PDF/páginas do edital (vagas, remuneração, taxa, prova objetiva, discursiva, TAF, curso de formação, desempate, cronograma) e não foram encontradas divergências materiais.
3. O edital foi confirmado em duas fontes oficiais independentes: PDF do Cebraspe (68 pp.) e DOE-TO nº 7.206, de 18/12/2026 (Suplemento, pp. 39–72). O contrato com o Cebraspe foi confirmado no DOE-TO nº 7.210, de 23/12/2026 (Contrato nº 2555/2026).
4. **Nenhuma retificação** do PCTO foi localizada até 28/12/2026 (API Cebraspe e DOE-TO 5855–5858).
5. **Ressalvas principais:** (a) a análise de incidência usa uma única prova análoga (PC-MA 2026, n=81 em escopo), com intervalos de confiança largos e validade externa limitada; (b) a biblioteca de materiais não conseguiu validar link oficial da Lei 3.461/2019, link direto do MRPR nem videoaulas gratuitas; (c) os 8 subagentes especialistas lançados em paralelo foram interrompidos pelo limite de uso gratuito do provedor, e a consolidação foi feita na sessão principal com reaproveitamento dos artefatos já gerados; (d) não houve segundo auditor humano/agente independente; (e) provas do concurso PC-TO 2014 não foram localizadas em fontes oficiais.
6. O desenvolvimento do aplicativo **não foi iniciado** e depende de aprovação explícita do usuário (seção 8).

---

## 2. Escopo, método e independência

### 2.1 O que foi auditado
- Documentos 1 (Situação), 2 (Edital), 3 (Mapa de conhecimento), 4 (Bancas/Questões), 5 (Materiais), 6 (Metodologia), 7 (Cronograma), 8 (Arquitetura dos agentes), 9 (Especificação do sistema).
- Dados: `questoes_mapeadas.csv`, `pcma26_questoes_classificadas.json`, `incidencia_por_disciplina.csv`, `incidencia_por_assunto.csv`, `cronograma.csv`, `materiais_verificados.csv`, `legislacao_federal_verificacao.json`, `api-evento-snapshot.json`.
- Fontes primárias: edital oficial em PDF/texto/páginas, DOE-TO 5854 e DOE 5855–5858, provas/gabaritos oficiais Cebraspe, textos de legislação do Planalto, PDF ALETO da Lei 4.653/2025.

### 2.2 Método
1. **Checagem automática (26 asserts):** soma de vagas, soma de pesos, cortes, taxa, remuneração, datas, mínimos, TAF, curso, soma de horas/questões/redações do cronograma, integridade das 100 questões e dos gabaritos A–E, contagem de escopo (81/19).
2. **Amostragem manual:** leitura de trechos do edital nas páginas citadas e confronto com as afirmações dos documentos.
3. **Conferência de integridade dos dados:** abertura dos PDFs, extração de texto, verificação de que os gabaritos têm letras A–E válidas e de que o cronograma soma exatamente 253 h, 1.390 questões e 24 redações.
4. **Reexecução de scripts:** `questoes_extrair_pcma.py` (100/100 questões parseadas), `incidencia_analise.py`, `cronograma_gerar.py`, `auditoria_checks.py`.

### 2.3 Limitação de independência (registro honesto)
A auditoria foi realizada na mesma sessão principal que consolidou os documentos, pois os subagentes especializados (`pcto-*`) lançados em paralelo falharam com a mensagem **"Free usage limit reached"** do provedor. Antes da falha, os subagentes geraram artefatos parciais relevantes (catálogo de eventos/provas Cebraspe, provas baixadas, textos de legislação, padrões de resposta), que foram reaproveitados e conferidos. Não houve, portanto, um auditor independente em sessão separada. **Recomendação:** antes de iniciar o desenvolvimento do aplicativo, agendar uma reauditoria independente (humana ou outro agente com cota disponível) usando o protocolo da skill `pcto-auditoria-validacao`.

---

## 3. Resultado das verificações automáticas

Saída de `pesquisa/scripts/auditoria_checks.py` (28/12/2026): **26 OK, 0 falhas**.

| # | Verificação | Resultado |
|---:|---|---|
| 1 | Vagas somam 323 (226+33+32+16+16) | OK |
| 2 | Cortes classificatórios somam 1.615 (1.130+165+160+80+80) | OK |
| 3 | Pesos somam 80 (17+10+10+7×5+4+4) | OK |
| 4 | Taxa R$ 220,00 citada no edital | OK |
| 5 | Remuneração R$ 7.917,97 citada | OK |
| 6 | Data das provas 25/04/2027 citada | OK |
| 7 | Inscrição 11/01 a 01/02/2027 citada | OK |
| 8 | Mínimo da objetiva 40,00 citado | OK |
| 9 | Máximo de 15 linhas na discursiva citado | OK |
| 10 | NPD mínimo 10,00 citado | OK |
| 11 | TAF: 25 repetições masculino | OK |
| 12 | TAF: 20 repetições feminino | OK |
| 13 | TAF: abdominal 35 (masculino) | OK |
| 14 | TAF: abdominal 28 (feminino) | OK |
| 15 | TAF: 2ª tentativa prevista | OK |
| 16 | Corrida 2.200 m | OK |
| 17 | Corrida 1.800 m | OK |
| 18 | Shuttle run 12 s / 14 s | OK |
| 19 | Curso de formação: 450 horas-aula | OK |
| 20 | Cronograma soma 253 h | OK |
| 21 | Cronograma soma 1.390 questões | OK |
| 22 | Cronograma soma 24 redações | OK |
| 23 | 100 questões PC-MA extraídas | OK |
| 24 | 100/100 com gabarito A–E válido | OK |
| 25 | 81 questões em escopo | OK |
| 26 | 19 questões fora do escopo | OK |

---

## 4. Amostragem manual — fatos confirmados contra fonte primária

| Fato verificado | Valor confirmado | Fonte | Status |
|---|---|---|---|
| Cargo e edital | Oficial Investigador de Polícia Civil; Edital nº 1, de 17/12/2026 (Cebraspe); publicado no DOE nº 7.206, de 18/12/2026 | Edital p. 1; DOE 7.206 p. 39 | Confirmado |
| Banca e contrato | Cebraspe; Contrato nº 2555/2026, processo 2026/23000/009378, 452 vagas | Edital item 1.1; DOE 7.210 p. 37 | Confirmado |
| Vagas | 323 (226 AC, 33 PcD, 32 negros, 16 indígenas, 16 quilombolas) | Edital item 4.1, p. 3 | Confirmado |
| Remuneração/jornada | R$ 7.917,97; 40 h | Edital item 2, p. 2 | Confirmado |
| Requisitos | Graduação em qualquer área + CNH B | Edital item 2 e 3.6, p. 2 | Confirmado |
| Taxa e inscrição | R$ 220,00; 11/01 a 01/02/2027 (provável); pagamento 26/02/2027 | Edital item 6.1, p. 14; Anexo I | Confirmado (valor/regra); provável (datas) |
| Prova objetiva | 80 questões A–E, 1 ponto, mínimo 40,00; 12 disciplinas com pesos 17/10/10/5×7/4/4 | Edital item 8.2, p. 24 | Confirmado |
| Cortes | 1.130 / 165 / 160 / 80 / 80 | Edital item 8, pp. 24–25 | Confirmado |
| Discursiva | Redação até 15 linhas, 20 pontos, NPD = NC − (4×NE÷TL), mínimo 10,00 | Edital item 9, pp. 26–27 | Confirmado |
| TAF | Flexão 25/20; abdominal 35/28; shuttle 12/14 s; corrida 2.200/1.800 m; 2ª tentativa exceto corrida; toxicológico após testes | Edital item 11, pp. 41–47 | Confirmado |
| Curso de formação | 450 h/aula; presença ≥ 90% por disciplina; média ≥ 70; nota ≥ 50 por disciplina | Edital item 15, pp. 53–54 | Confirmado |
| Desempate | Idade ≥ 60; nota da objetiva; jurado; maior idade; horário de nascimento | Edital item 14.8, pp. 52–53 | Confirmado |
| Data das provas | 25/04/2027 (provável) | Anexo I, p. 64 | Provável |
| Retificações | Nenhuma até 28/12/2026 | API Cebraspe; DOE 5855–5858 | Confirmado (ausência) |
| Legislação federal | 29 textos do Planalto com HTTP 200 e texto extraído | `legislacao_federal_verificacao.json` | Confirmado |
| Lei 4.653/2025 | PDF ALETO aberto; notícia oficial do Governo TO (14/04/2025); altera Lei 3.461/2019 e outras | https://www.al.to.leg.br/arquivos/lei_4653-2025_74383.PDF | Confirmado |
| Prova PC-MA 2026 | 100 questões A–E, gabaritos preliminares oficiais, 81 em escopo PCTO | PDFs Cebraspe; CSV/JSON | Confirmado (dados); preliminar (gabarito) |

**Divergência registrada (baixa severidade):** o PDF do Cebraspe indica edital "de 17/12/2026"; o DOE-TO nº 7.206, de 18/12/2026, publica o ato com data de "18 de dezembro de 2026". Os documentos tratam a divergência de forma explícita; não há impacto prático identificado.

---

## 5. O que não foi possível confirmar

| Item | Situação | Impacto | Encaminhamento |
|---|---|---|---|
| Banca, edital, cargos e provas do concurso PC-TO 2014 | Não localizados em fontes oficiais; notícia do Governo TO (F06) só afirma que o último concurso foi em 2014 | Médio (análise histórica) | Nova busca em DOE-TO histórico, ALETO, jornais oficiais e arquivos da banca; não usar dados de terceiros como oficiais |
| Retificações futuras | Não existem até 28/12/2026; podem surgir | Alto (pode alterar datas/conteúdo) | Monitoramento semanal (seção 7) |
| Calendário das fases seguintes (exames médicos, TAF, psicológica, investigação social, curso) | Não publicado | Médio (planejamento pós-prova) | Acompanhar editais específicos |
| Link oficial da Lei Estadual 3.461/2019 | Não localizado/verificado diretamente nesta sessão | Médio (4 questões de Legislação Especial) | Buscar no ALETO/SAPL/DOE-TO; validar antes de incluir como link no app |
| Link direto do Manual de Redação da Presidência da República (MRPR) | URL testada retornou HTTP 404 | Médio (redação oficial) | Localizar edição vigente na página oficial da Presidência da República |
| Videoaulas/cursos gratuitos específicos | Não verificados (Escola Virtual de Governo testada retornou 404) | Médio (didática para iniciante) | Verificar canais oficiais e registrar URL, data e status |
| Acesso automatizado ao IBGE e Qconcursos | HTTP 403 (proteção anti-bot) | Baixo/Médio | Consulta manual ou APIs oficiais; registrar dados usados |
| Edição VLibras completa | Download caiu em 262.144 de 303.432 bytes | Baixo (PDF oficial íntegro disponível) | Rebaixar com script de range |
| Gabaritos definitivos da PC-MA 2026 | Apenas preliminares baixados | Baixo/Médio | Reconsultar evento `pc_ma_26_investigador` |
| Questões/prova oficial do PCTO | Ainda não existem (prova em 25/04/2027) | Alto para incidência | Incorporar após divulgação oficial |

---

## 6. Achados da auditoria e classificação

| ID | Achado | Severidade | Evidência | Ação recomendada |
|---|---|---|---|---|
| A01 | Incidência baseada em uma única prova análoga (PC-MA 2026), n=81 em escopo, com IC95% largos e classificação curada | Médio | Documento 4, seções 5.3–5.5 | Tratar o ranking como preliminar; atualizar quando houver mais provas e a do PCTO; não prometer distribuição futura |
| A02 | Ausência de link oficial validado para a Lei 3.461/2019, MRPR e videoaulas gratuitas | Médio | Documento 5, seções 2.2 e 3 | Validar antes de inserir no app; manter links fora do kit até verificação |
| A03 | Subagentes especialistas interrompidos por limite de uso gratuito; consolidação feita na sessão principal | Médio (processo) | Mensagens de erro "Free usage limit reached" para 8 subagentes | Reauditoria independente com cota disponível antes do desenvolvimento |
| A04 | Divergência de data do edital (17/12 no Cebraspe; 18/12 no DOE) | Baixo | Edital p. 1 vs DOE 7.206 p. 39 | Já registrada nos Documentos 1, 2 e 10; não altera prazos |
| A05 | Gabaritos da PC-MA 2026 são preliminares | Baixo | PDFs de gabarito preliminar | Reconsultar gabarito definitivo; reexecutar `questoes_extrair_pcma.py` |
| A06 | Dependência de julgamento no custo relativo (15% do IP) | Baixo | Documento 4, seção 5.1 | Explicitar em qualquer exibição de prioridade; teste de sensibilidade futuro |
| A07 | Prazos do Anexo I são prováveis | Médio | Anexo I, p. 65 | Recalcular cronograma se houver edital de alteração |
| A08 | Data de referência 28/12/2026; informações podem envelhecer | Médio | Todos os documentos | Atualizar registro de fontes e monitorar fontes oficiais |

**Nenhum achado crítico ou alto** foi identificado: valores do edital, somas, fórmulas, datas e links legais federais verificados estão consistentes.

---

## 7. Fontes que precisam ser monitoradas

| Fonte | URL / referência | O que verificar | Frequência sugerida |
|---|---|---|---|
| API do evento PCTO Oficial (Cebraspe) | https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial | `arquivosEdital`, `arquivosGabarito`, retificações, status, período de inscrição | Semanal e antes de cada marco |
| Portal do concurso (Cebraspe) | https://www.cebraspe.org.br/concursos/pc_to_26_oficial | Comunicados, editais, gabaritos, resultados | Semanal |
| DOE-TO | https://doe.to.gov.br/ (download por `/diario/<id>/download`) | Retificações, contratos, convocações, editais de etapas | Semanal (edições novas) |
| Governo do TO / SECOM | https://www.to.gov.br/ | Notícias oficiais do concurso | Quinzenal |
| ALETO | https://www.al.to.leg.br/ | Leis estaduais (3.461/2019, 4.653/2025 e alterações) | Mensal |
| Planalto | https://www.planalto.gov.br/ | Alterações nas leis federais do edital (itens 18.32–18.33: vigência até a publicação do edital; jurisprudência até 30 dias antes da prova) | Mensal / antes da prova |
| Cebraspe — eventos correlatos | `pc_ma_26_investigador` e outros | Gabaritos definitivos e novas provas A–E | Mensal |
| Banca/PC-TO 2014 | DOE-TO histórico, ALETO, arquivos públicos | Banca, edital e provas de 2014 | Uma rodada dedicada |

---

## 8. Limitações técnicas e decisões que dependem de aprovação

### 8.1 Limitações técnicas
- A extração das questões funciona para a PC-MA 2026 (100/100), mas o parser é específico para o layout do Cebraspe naquele caderno; outras provas exigirão ajuste e revisão manual.
- A classificação por assunto/tópico da PC-MA é curada e não foi revisada por segundo classificador; há questões ambíguas (ex.: Q87 Penal × CPP; Q65 LONPC × Legislação Especial).
- O cronograma pressupõe disponibilidade uniforme de 2h30/dia; a aderência real ainda não foi medida.
- O conteúdo de Informática é o mais extenso e o mais sujeito a desatualização tecnológica/legislativa; revisar antes da prova.
- Não foram avaliados direitos autorais/termos de uso de questões de plataformas; o banco atual usa provas oficiais Cebraspe e dados públicos.
- A especificação do sistema (Documento 9) é funcional; não há protótipo, código ou orçamento de desenvolvimento.

### 8.2 Decisões pendentes (usuário)
1. **Aprovar a fase de pesquisa** e autorizar (ou não) o início do desenvolvimento do aplicativo.
2. **Plataforma do MVP:** PWA local-first (recomendado) / desktop / mobile nativo / web com backend.
3. **Escopo do MVP:** módulos essenciais (Hoje, Atividade, Questões, Revisão, Redação, TAF) ou incluir simulados e monitor de editais já na primeira versão.
4. **Uso de IA:** permitir conteúdo gerado com selo ou manter apenas conteúdo verificado.
5. **Questões:** usar somente provas oficiais Cebraspe + autorais, ou avaliar assinatura de plataforma (exige validação de termos e custos).
6. **Monitoramento:** rotina local agendada ou serviço em nuvem (custo/privacidade).
7. **Reauditoria independente** antes do desenvolvimento, se desejar cumprir integralmente a separação produção × auditoria.

---

## 9. Conclusão

Os Documentos 1–9 cumprem os requisitos de conteúdo da fase de pesquisa, com fatos-âncora confirmados em fontes oficiais e dados reproduzíveis. As ressalvas são compatíveis com um veredito **APROVADO COM RESSALVAS**: a base é confiável para iniciar a preparação e planejar o sistema, mas a incidência é preliminar, alguns links de materiais ainda precisam ser validados e a auditoria não foi conduzida por revisor independente devido ao limite de uso dos subagentes. Nenhum dado foi inventado; lacunas foram declaradas explicitamente.

**Próximo passo recomendado:** apresentar os 10 documentos ao usuário, obter decisão sobre as questões da seção 8.2 e, somente após aprovação explícita, iniciar o desenvolvimento do aplicativo (Documento 9). Antes ou durante esse processo, executar a reauditoria independente e validar os links pendentes.

---

## 10. Anexo — arquivos e scripts de auditoria

- `pesquisa/scripts/auditoria_checks.py` — 26 checagens automáticas (saída 26/26 OK).
- `pesquisa/scripts/questoes_extrair_pcma.py` — extração e gabaritos (100/100).
- `pesquisa/scripts/incidencia_analise.py` — classificação curada, IC95%, IP e CSVs.
- `pesquisa/scripts/cronograma_gerar.py` — geração do `cronograma.csv`.
- `pesquisa/scripts/materiais_verificar_urls.py` — verificação HTTP dos links.
- `pesquisa/scripts/baixar_doe_recentes.py`, `baixar_doe_5854.py`, `verificar_retificacoes.py` — monitoramento DOE/API.
- `pesquisa/registro-fontes.md` — fichas F01–F11 e complementos.
- `pesquisa/log-pesquisa.md` — registro cronológico.
