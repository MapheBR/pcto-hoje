# Documento 8 — Arquitetura dos Agentes de Pesquisa PCTO

**Projeto:** Central Inteligente de Preparação PCTO — concurso PC/TO, cargo **Oficial Investigador de Polícia Civil** (Edital nº 1, Cebraspe, 2026/2027).
**Versão:** 1.0 — 28/12/2026.
**Escopo:** documenta a equipe de pesquisa real criada no OpenCode (10 agentes e 12 skills), seus papéis, entradas/saídas, permissões, regras de evidência, fluxo de trabalho e critérios de qualidade. **Não** descreve o aplicativo (ver Documento 9); o desenvolvimento do aplicativo não foi iniciado.

---

## 1. Objetivo da arquitetura

Criar uma equipe de pesquisa reproduzível, com especialização por domínio e separação entre **produção** e **auditoria**, capaz de:

1. Ler integralmente o edital oficial e verificar retificações;
2. Investigar banca, provas, incidência, materiais, legislação, metodologia e cronograma com fontes rastreáveis;
3. Registrar fontes, datas de consulta, evidências e status de confiança;
4. Produzir os 10 documentos da fase de pesquisa;
5. Ser auditada de forma independente antes da entrega.

**Princípio central:** nenhuma afirmação factual sem fonte verificável; o que não foi confirmado é declarado como lacuna, nunca preenchido por suposição.

---

## 2. Estrutura de arquivos no workspace

```
.opencode/
  agents/
    pcto-diretor.md
    pcto-editais.md
    pcto-bancas.md
    pcto-questoes.md
    pcto-incidencia.md
    pcto-conteudo.md
    pcto-metodologia.md
    pcto-legislacao.md
    pcto-cronograma.md
    pcto-auditor.md
  skills/
    pcto-pesquisa-aprofundada/SKILL.md
    pcto-verificacao-fontes/SKILL.md
    pcto-analise-editais/SKILL.md
    pcto-analise-provas/SKILL.md
    pcto-estatistica-questoes/SKILL.md
    pcto-pesquisa-legislacao/SKILL.md
    pcto-incidencia-assuntos/SKILL.md
    pcto-avaliacao-materiais/SKILL.md
    pcto-planejamento-estudos/SKILL.md
    pcto-revisao-recuperacao/SKILL.md
    pcto-auditoria-validacao/SKILL.md
    pcto-cronogramas-adaptativos/SKILL.md
pesquisa/
  BRIEFING-EQUIPE.md          # fatos-âncora conferidos no edital oficial
  registro-fontes.md          # fichas F01... com URL, data, tipo, status
  log-pesquisa.md             # registro cronológico
  parciais/                   # relatórios dos especialistas (01... a 09...)
  documentos/                 # 10 documentos finais (01... a 10...)
  dados/                      # CSVs e JSONs de apoio (questões, normas, cronograma)
  fontes-primarias/           # PDFs, HTMLs, textos extraídos, DOE, provas
  scripts/                    # scripts Python reprodutíveis por prefixo de especialista
```

Cada agente é um arquivo Markdown com frontmatter YAML (`description`, `mode: subagent`, `permissions`) e corpo em português do Brasil que funciona como *system prompt*. Cada skill é uma pasta com `SKILL.md` contendo procedimento executável, critérios de qualidade e resultado esperado.

---

## 3. Decisões de configuração (OpenCode V2)

| Decisão | Implementação | Justificativa |
|---|---|---|
| Formato dos agentes | `.opencode/agents/<id>.md`, `mode: subagent` | Configuração V2 do OpenCode; agentes ficam disponíveis à ferramenta `subagent` sem poluir o modo primário. |
| Modelo | campo `model` omitido | Cada agente herda o modelo da sessão, evitando dependência de um provedor específico. |
| Subagentes aninhados | permissão `subagent: deny` para todos os agentes | Evita delegação em cascata, custo imprevisível e perda de controle sobre entregáveis. A orquestração fica com a sessão principal. |
| Ferramentas | `read`, `glob`, `grep`, `edit`, `shell`, `webfetch`, `websearch`, `skill` permitidas; `subagent` negada | Os especialistas precisam ler fontes, executar scripts Python, consultar a web e gravar seus parciais; não precisam criar novos agentes. |
| Skill no projeto | `.opencode/skills/pcto-*/SKILL.md` | As 12 skills PCTO ficam versionadas junto ao projeto e são carregadas pelo nome `pcto-*`. |
| Execução paralela | subagentes independentes disparados em paralelo; dependências declaradas | Editais, bancas, questões, materiais, metodologia e legislação podem rodar simultaneamente; incidência e cronograma podem consultar parciais já gravados. |
| Persistência | arquivos em `pesquisa/` (não apenas contexto) | Permite auditoria, retomada de sessão e rastreabilidade de cada número até a fonte. |
| Dados sensíveis | nenhum; fontes públicas | O projeto não coleta dados pessoais de candidatos nem conteúdo protegido. |

Teste realizado: um agente customizado `pcto-*` foi invocado com sucesso via ferramenta `subagent`, confirmando o reconhecimento imediato da configuração de projeto.

---

## 4. Equipe de agentes (10)

### 4.1 Visão geral

| # | Agente (id) | Papel | Entregável principal | Depende de |
|---|---|---|---|---|
| 1 | `pcto-diretor` | Diretor de Pesquisa | Consolidação, resolução de conflitos, `contradicoes.md` (quando necessário) | Todos os parciais |
| 2 | `pcto-editais` | Especialista em Editais | `parciais/01-analise-edital.md` | Edital oficial + DOE + API |
| 3 | `pcto-bancas` | Especialista em Bancas | `parciais/02-analise-bancas.md` | Fontes Cebraspe e históricas |
| 4 | `pcto-questoes` | Especialista em Questões e Provas Anteriores | `parciais/03-provas-anteriores.md`, PDFs, `dados/questoes_mapeadas.csv` | Fontes oficiais de provas |
| 5 | `pcto-incidencia` | Analista de Incidência | `parciais/04-incidencia.md`, CSVs estatísticos | `03` e/ou coleta própria |
| 6 | `pcto-conteudo` | Especialista em Conteúdo e Materiais | `parciais/05-materiais.md`, `dados/materiais_verificados.csv` | Edital (conteúdo programático) |
| 7 | `pcto-metodologia` | Especialista em Metodologia | `parciais/06-metodologia.md` | Edital, pesos, carga horária |
| 8 | `pcto-legislacao` | Especialista em Legislação e Conhecimentos Regionais | `parciais/07-legislacao-regional.md`, `dados/normas_verificadas.csv` | Fontes oficiais |
| 9 | `pcto-cronograma` | Estrategista de Cronograma | `parciais/08-cronograma.md`, `dados/cronograma.csv` | Editais, metodologia, incidência |
| 10 | `pcto-auditor` | Auditor de Qualidade | `parciais/09-auditoria.md` (e relatório de reauditoria) | Todos os documentos finais |

### 4.2 Descrição detalhada

**1. `pcto-diretor` — Diretor de Pesquisa**
- Missão: coordenar prioridades, distribuir tarefas, resolver contradições e consolidar evidências antes da auditoria.
- Entradas: briefing, registro de fontes, parciais numerados.
- Saídas: atualizações em `log-pesquisa.md` e `registro-fontes.md`; `contradicoes.md`; orientações de consolidação.
- Regras específicas: prevalece a fonte de maior nível; divergência entre fontes é registrada, não silenciada.

**2. `pcto-editais` — Especialista em Editais**
- Missão: ler integralmente editais, retificações e anexos; extrair regras, prazos, requisitos, critérios e lacunas com referência item/página.
- Foco: itens 5 (reservas e heteroidentificação), 6 (inscrição, isenção, atendimento especializado), 10 (exames médicos), 11 (TAF), 12–13 (psicológica e investigação social), 14–18 (nota, curso de formação, recursos, disposições finais), 19 e Anexos I–IV.
- Verificação de retificações: API Cebraspe, portal, busca web e DOE-TO.

**3. `pcto-bancas` — Especialista em Bancas**
- Missão: caracterizar o Cebraspe e a banca de concursos anteriores da PC-TO; identificar estilo de cobrança, formato, correção da discursiva e peculiaridades.
- Alerta obrigatório: o edital cita "Método Cespe", mas a prova objetiva é múltipla escolha A–E (não certo/errado).

**4. `pcto-questoes` — Especialista em Questões e Provas Anteriores**
- Missão: localizar, baixar, catalogar e mapear provas e gabaritos oficiais relevantes (PC-TO 2014, Cebraspe em cargos policiais/segurança e concursos compatíveis).
- Produtos: catálogo de provas, PDFs em `fontes-primarias/provas/`, CSV de questões quando houver extração reprodutível; zero invenção de questões/gabaritos.

**5. `pcto-incidencia` — Analista de Incidência**
- Missão: medir frequência de disciplinas e tópicos em provas reais, com método estatístico reprodutível (frequência, IC95% de Wilson, comparação com pesos do edital e índice de prioridade explícito).
- Se a base for insuficiente, entrega ranking preliminar rotulado como baseado no edital + dificuldade declarada, com limitações e protocolo de atualização.

**6. `pcto-conteudo` — Especialista em Conteúdo e Materiais**
- Missão: montar biblioteca de materiais para as 12 disciplinas, verificar cada link, avaliar com rubrica 1–5 e selecionar kit mínimo inicial.
- Regra: não recomendar link não verificado; registrar falhas; sem preços ou avaliações inventadas.

**7. `pcto-metodologia` — Especialista em Metodologia**
- Missão: desenhar método de preparação para iniciante com ~2h30/dia (~17 semanas): princípios de aprendizagem, ciclo de estudos por pesos, rotina diária, questões, redação, TAF, fases pós-prova, indicadores e gatilhos de ajuste.
- Produto: `parciais/06-metodologia.md`.

**8. `pcto-legislacao` — Especialista em Legislação e Conhecimentos Regionais**
- Missão: verificar e fichar normas do conteúdo programático (federal, estadual TO, CTB etc.) e preparar guia de História e Geografia do Tocantins com fontes oficiais/acadêmicas.
- Produtos: `parciais/07-legislacao-regional.md`, `dados/normas_verificadas.csv`.

**9. `pcto-cronograma` — Estrategista de Cronograma**
- Missão: construir cronograma adaptativo de 28/12/2026 até as etapas do concurso, em camadas macro/semanal/diária, com marcos oficiais do Anexo I, buffer, alocação de horas e protocolo de adaptação.
- Produtos: `parciais/08-cronograma.md`, `dados/cronograma.csv`.

**10. `pcto-auditor` — Auditor de Qualidade**
- Missão: auditoria independente dos 10 documentos contra fontes primárias, com amostragem, classificação de achados (crítico/alto/médio/baixo) e veredito formal (`APROVADO`, `APROVADO COM RESSALVAS`, `REPROVADO`).
- Não corrige os documentos: aponta achados para correção pela produção e reaudita.

---

## 5. Matriz agentes × skills (12 skills)

| Skill (`pcto-*`) | Finalidade | Usada principalmente por |
|---|---|---|
| `pcto-pesquisa-aprofundada` | Investigar tema com triangulação, registro e síntese | Todos os especialistas |
| `pcto-verificacao-fontes` | Classificar fontes por nível, registrar status e resolver conflitos | Todos |
| `pcto-analise-editais` | Checklist de leitura integral de edital e anexos | `pcto-editais`, `pcto-cronograma` |
| `pcto-analise-provas` | Localizar, baixar, catalogar e mapear provas/gabaritos | `pcto-questoes`, `pcto-bancas` |
| `pcto-estatistica-questoes` | Frequências, IC95%, índices e limitações | `pcto-incidencia` |
| `pcto-pesquisa-legislacao` | Verificar vigência, links oficiais e dispositivos | `pcto-legislacao` |
| `pcto-incidencia-assuntos` | Cruzar taxonomia do edital com pesos e prioridades | `pcto-incidencia`, `pcto-cronograma` |
| `pcto-avaliacao-materiais` | Rubrica de avaliação e kit mínimo | `pcto-conteudo` |
| `pcto-planejamento-estudos` | Converter edital e carga horária em plano executável | `pcto-metodologia`, `pcto-cronograma` |
| `pcto-revisao-recuperacao` | Revisão espaçada, recuperação ativa, caderno de erros | `pcto-metodologia`, `pcto-cronograma` |
| `pcto-auditoria-validacao` | Protocolo de auditoria independente e veredito | `pcto-auditor` |
| `pcto-cronogramas-adaptativos` | Construção, monitoramento e replanejamento do cronograma | `pcto-cronograma` |

Cada skill contém: descrição, entradas, procedimento numerado, critérios de qualidade e resultado esperado. O conteúdo completo está em `.opencode/skills/<id>/SKILL.md`.

---

## 6. Fluxo de execução

```
Fase 1  Ambiente e documentação OpenCode
  └─> Fase 2  Ferramentas (websearch, webfetch, Python/requests, PyMuPDF, subagent)
        └─> Fase 3  Equipe (10 agentes + 12 skills + briefing + registro de fontes)
              └─> Fase 4  Pesquisas paralelas
                    ├─ editais      ─> 01-analise-edital.md
                    ├─ bancas       ─> 02-analise-bancas.md
                    ├─ questoes     ─> 03-provas-anteriores.md + provas + CSV
                    ├─ incidencia   ─> 04-incidencia.md (consome 03 ou coleta própria)
                    ├─ conteudo     ─> 05-materiais.md + CSV
                    ├─ metodologia  ─> 06-metodologia.md
                    ├─ legislacao   ─> 07-legislacao-regional.md + CSV
                    └─ cronograma   ─> 08-cronograma.md + CSV (consome 04/06/07 se disponíveis)
              └─> Fase 5  Validação (Diretor confronta briefing x parciais x fontes; contradições)
              └─> Fase 6  Mapa de Conhecimento (Doc 3)
              └─> Fase 7  Estratégia e Cronograma (Docs 6 e 7)
              └─> Fase 8  Especificação do Sistema (Doc 9)
              └─> Fase 9  Auditoria independente (pcto-auditor -> 09-auditoria + Doc 10)
              └─> Fase 10 Apresentação ao usuário (10 documentos + resumo executivo)
```

**Regra de precedência em caso de conflito:** fonte oficial/normativa (nível 1) > banca (nível 2) > instituição reconhecida (nível 3) > plataforma/imprensa especializada (nível 4) > relato (nível 5). Em empate de nível, prevalece a fonte mais recente e/ou o documento oficial do certame.

---

## 7. Contratos de entrada e saída

### 7.1 Entradas comuns obrigatórias
Todo agente deve, antes de produzir:
1. Ler `pesquisa/BRIEFING-EQUIPE.md` (fatos-âncora) e `pesquisa/registro-fontes.md`;
2. Respeitar a data de referência (28/12/2026, horário de Brasília);
3. Consultar as páginas do edital em `pesquisa/fontes-primarias/edital-oficial-paginas/` quando precisar de citação literal;
4. Registrar achados e divergências no seu parcial, sem editar arquivos de outros especialistas nem o briefing.

### 7.2 Saídas
- Parciais numerados em `pesquisa/parciais/` (um por especialista).
- Dados estruturados em `pesquisa/dados/` com prefixo do especialista (`questoes_`, `incidencia_`, `materiais_`, `legislacao_`, `cronograma_`, `bancas_`).
- Scripts reprodutíveis em `pesquisa/scripts/` com prefixo do especialista.
- Evidências brutas em `pesquisa/fontes-primarias/` com nomes descritivos.

### 7.3 Formato mínimo de um parcial
1. Cabeçalho (título, agente, data de referência);
2. Método e fontes utilizadas (URL, data de consulta, status);
3. Resultados em tabelas/listas com referência a item e página do edital quando aplicável;
4. Separação explícita entre **fato confirmado**, **inferência** e **recomendação**;
5. Limitações e lacunas;
6. Arquivos gerados;
7. O que falta verificar.

---

## 8. Política de evidências e rótulos

| Rótulo | Significado | Uso permitido |
|---|---|---|
| `confirmada` | Fonte oficial/normativa ou banca, verificada na data de consulta | Pode ser afirmada como fato do certame |
| `provável` | Fonte competente sem confirmação primária, ou duas secundárias independentes | Deve ser apresentada como provável e sujeita a confirmação |
| `não confirmada` | Indício, relato ou busca sem êxito | Não pode virar afirmação factual; listar como lacuna |
| `não previsto no edital` | Ponto ausente do edital | Usado para lacunas que dependerão de editais futuros |
| `refutada` | Contradita por fonte oficial | Registrada com a fonte que refuta |

Regras adicionais:
- Prova oficial ≠ simulado ≠ questão de plataforma: a origem é sempre identificada.
- Estatísticas só aparecem com numerador, denominador e método; `n` sempre visível.
- Nada de datas, links, preços ou estatísticas de memória sem verificação.
- Divergências entre fontes são registradas com as duas versões e a regra de prevalência.

---

## 9. Papel do Diretor e da Auditoria

- **Diretor (`pcto-diretor`)**: integra os parciais, resolve ou escala conflitos, mantém o registro de fontes e o log, e prepara a consolidação dos 10 documentos. Não é um "segundo autor" que reescreve o trabalho dos especialistas sem registro.
- **Auditor (`pcto-auditor`)**: atua depois da consolidação, de forma independente, com amostragem contra fontes primárias. Verifica:
  - integridade e rastreabilidade (cada número/fato tem fonte);
  - consistência entre documentos (datas, pesos, índices do TAF, valores);
  - cobertura do edital e dos requisitos do usuário;
  - separação de cargos (Oficial Investigador ≠ Delegado ≠ Perito);
  - tratamento correto de lacunas e dados não confirmados.
- Achados são classificados e registrados; a produção corrige; o auditor reaudita até veredito favorável ou decisão fundamentada do usuário.

---

## 10. Reprodutibilidade e manutenção

- Todos os scripts são Python 3.11 com `requests`, `PyMuPDF`/`pymupdf`, `pandas`, `bs4`, executados com `python -X utf8` e `PYTHONIOENCODING=utf-8`.
- Fontes primárias ficam salvas localmente (`fontes-primarias/`), com URLs originais registradas.
- O registro de fontes e o log são atualizados a cada rodada de verificação; datas de consulta são explícitas.
- Reconsultas programadas: API do Cebraspe e DOE-TO (semanalmente ou antes de marcos), até a publicação de novas retificações/editais.
- Limitações conhecidas: sites com TLS/transporte instável (ex.: `pc.to.gov.br`) podem exigir fallback via Python; a disponibilidade de provas oficiais da PC-TO 2014 e de provas Cebraspe compatíveis depende de localização em fontes públicas; o cronograma oficial das fases posteriores ainda não foi publicado.

---

## 11. Critérios de aceitação desta arquitetura

- [x] 10 agentes criados em `.opencode/agents/` com `mode: subagent`, permissões e prompt;
- [x] 12 skills criadas em `.opencode/skills/` com procedimento, critérios e resultado esperado;
- [x] Agentes reconhecidos pelo OpenCode (teste com agente customizado via `subagent`);
- [x] Briefing de fatos-âncora e registro de fontes iniciais;
- [x] Fluxo de dependências documentado;
- [x] Política de evidências e rótulos documentada;
- [x] Separação produção × auditoria;
- [x] Nenhum agente com permissão de criar subagentes;
- [x] Nenhum modelo fixado (herança do modelo da sessão).

---

## 12. Nota de execução (28/12/2026)

Os 8 subagentes especialistas foram lançados em paralelo (editais, bancas, questões, incidência, materiais, metodologia, legislação e cronograma), mas todos foram interrompidos pelo limite de uso gratuito do provedor (`Free usage limit reached`) antes de gravarem seus parciais. Apesar disso, os subagentes produziram artefatos brutos úteis antes da interrupção — catálogo de eventos e provas do Cebraspe, download de provas/gabaritos/padrões de resposta, verificação de 29 normas federais e scripts de apoio —, que foram reaproveitados e conferidos na sessão principal. As pesquisas restantes (extração e classificação das questões, incidência, síntese dos materiais, metodologia, cronograma e redação dos 10 documentos) foram concluídas na sessão principal, com auditoria técnica documentada no Documento 10. A arquitetura permanece válida e reutilizável; recomenda-se reexecutar a auditoria com um agente independente quando houver cota disponível.
