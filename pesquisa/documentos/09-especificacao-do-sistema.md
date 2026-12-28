# Documento 9 — Especificação do Sistema

**Nome de trabalho:** Central Inteligente de Preparação PCTO (app do estudante).
**Status:** especificação funcional para aprovação — **nenhum código de aplicativo foi desenvolvido**.
**Base:** Documentos 1–8 (edital, mapa de conhecimento, banca/incidência, materiais, metodologia, cronograma e arquitetura de agentes).
**Data:** 28/12/2026.

---

## 1. Visão e princípios

### 1.1 Objetivo
Um aplicativo pessoal que responde, todos os dias, à pergunta **"O que eu preciso fazer hoje?"** e entrega ao estudante a próxima atividade pronta — disciplina, assunto, material, tempo, questões e revisão — sem exigir que ele planeje, pesquise ou decida o que estudar.

### 1.2 Princípios de produto
1. **Orientação antes de dados:** a tela inicial mostra a atividade atual e a próxima, não dashboards.
2. **Simplicidade radical:** uma ação principal por tela; botões grandes; linguagem clara; sem menus profundos.
3. **Conteúdo > decoração:** a qualidade e a atualidade do conteúdo importam mais que gráficos.
4. **Evidência e proveniência:** toda questão, material e fato do concurso tem origem registrada (oficial, banca, plataforma) e status.
5. **Nada inventado:** o sistema não cria questões fictícias como se oficiais, nem afirma dados sem fonte.
6. **Adaptativo, não punitivo:** o plano se ajusta ao ritmo real do estudante, sem gerar culpa ou filas infinitas.
7. **Transparência:** o estudante pode ver *por que* aquela atividade foi escolhida hoje.
8. **Local-first e privado:** dados do estudante ficam no dispositivo/servidor pessoal; mínimo de dados pessoais.

### 1.3 Fora de escopo (não fazer)
- Rede social, ranking público, gamificação competitiva.
- Painéis administrativos complexos, gráficos decorativos, dezenas de cards.
- Geração automática de questões apresentadas como oficiais.
- Substituir professor, médico ou profissional de educação física.
- Alterar automaticamente fatos confirmados do concurso com base em notícias não oficiais.

---

## 2. Usuário e contexto

- **Usuário único:** estudante iniciante, ~2h30/dia, 6 dias de estudo + 1 dia leve.
- **Dispositivos:** celular (principal) e computador (secundário); uso offline quando possível.
- **Horizonte:** 28/12/2026 → 25/04/2027 (prova), com fases pós-prova (TAF, exames, psicológica, investigação social, curso de formação).
- **Dados iniciais:** concurso PC/TO — Oficial Investigador; edital e pesos já cadastrados; data da prova provável e editável; disponibilidade diária configurável.

---

## 3. Fluxos principais

### 3.1 Fluxo diário (feliz)
1. Estudante abre o app → tela **Hoje** mostra data, tempo disponível, progresso do dia, atividade atual e próxima.
2. Toca em **Iniciar** → tela **Atividade** com conteúdo, material/link, tempo e questões.
3. Estuda com temporizador; ao concluir, toca em **Concluir** e registra dificuldade (fácil/média/difícil) e observação opcional.
4. Responde às questões da atividade → recebe correção, explicação (se houver) e registro de erro.
5. App atualiza o progresso e exibe a próxima atividade; ao fim do dia, mostra o resumo e o que vem amanhã.

### 3.2 Fluxo de questão
1. Questão real é selecionada pelo motor (assunto estudado, revisão ou simulado).
2. Estudante escolhe alternativa; marca confiança (alta/média/baixa) opcionalmente.
3. App corrige com gabarito oficial, mostra origem e, se disponível, comentário; registra tentativa e causa de erro.
4. Erro entra no caderno de erros e na fila de revisão (D3/D7).

### 3.3 Fluxo de redação
1. App propõe tema e comando (15 linhas, 20 pontos) com base em atualidades/edital ou tema livre.
2. Estudante escreve no editor com contador de linhas e cronômetro.
3. Autoavaliação por rubrica (0–4 em 5 critérios), contagem de erros (NE) e cálculo do NPD estimado.
4. Redação entra no histórico; erros recorrentes viram cartões de revisão.

### 3.4 Fluxo de atualização oficial
1. Monitor consulta fontes oficiais (API Cebraspe, DOE-TO, portal) em periodicidade definida.
2. Se detecta novidade (retificação, edital, data), cria um **Aviso pendente de validação** com link e trecho.
3. Estudante (ou responsável) confirma ou descarta; só após confirmação o fato entra como "confirmado" e o cronograma é recalculado.
4. Notícias de terceiros entram apenas como "provável/alerta", nunca como fato confirmado.

---

## 4. Telas (6 principais + 2 de apoio)

### 4.1 Hoje (tela inicial)
**Pergunta:** o que faço agora?
- Cabeçalho: "Hoje, segunda-feira, 28/12/2026" + tempo disponível (ex.: 2h30).
- Barra de progresso do dia: "1 de 4 atividades concluídas · 35 min estudados".
- **Card da atividade atual:** disciplina, assunto, o que fazer (texto curto), tempo estimado, material/link direto, botão **Iniciar**.
- **Próxima atividade** (colapsada): uma linha com disciplina, assunto e tempo.
- Rodapé discreto: motivos da escolha ("Por que hoje? Revisão vencida + peso 17/80") e acesso às demais telas por ícones simples.
- Estado vazio: "Sem atividades para hoje. Descansar também faz parte." ou botão "Gerar plano do dia".

### 4.2 Atividade (execução)
- Título: disciplina + assunto; chip de tipo (Teoria / Questões / Revisão / Redação / TAF / Simulado).
- Conteúdo: instrução objetiva; link do material (abre em nova aba/app); tópicos exatos a estudar.
- Temporizador circular com iniciar/pausar/concluir; tempo alvo visível.
- Botão **Concluir atividade** (grande, fixo no rodapé).
- Ao concluir: feedback rápido de dificuldade + campo opcional de anotação; em seguida, tela de "Próxima atividade" (ex.: "Você concluiu Informática. Agora vamos para Língua Portuguesa.").

### 4.3 Questões
- Modo atividade ou simulado (cronometrado).
- Uma questão por tela; enunciado e alternativas A–E; navegação anterior/próxima; no simulado, sem correção imediata.
- Após responder: gabarito, origem (prova/ano/banca), comentário quando existir, botão "Meu erro" (causa: conteúdo/interpretação/descuido/chute).
- Ao final: placar, tempo, lista de erros e botão "Refazer erros em D3".

### 4.4 Revisão / Erros
- Lista de revisões vencidas hoje (flashcards e questões), uma por vez.
- Caderno de erros: filtros simples por disciplina; cada item mostra causa, regra e data de reaparecimento.
- Botão "Revisar agora" inicia sessão cronometrada de 10–15 min.

### 4.5 Redação
- Tema/comando, caixa de texto com contador de linhas (máx. 15), cronômetro.
- Rubrica de autoavaliação (5 critérios × 0–4), campo de erros (NE) e TL; cálculo automático do NPD estimado e aviso se < 10.
- Histórico simples (data, tema, NPD estimado) e botão "Reescrever".

### 4.6 TAF
- Plano da semana (3–4 sessões) com checklist; cronômetro/timer simples.
- Registro manual de resultados (flexão, abdominal, shuttle, corrida 12 min); gráfico simples de evolução por teste (uma linha, sem excesso).
- Lembretes de segurança e atestado médico.

### 4.7 Avisos / Editais (apoio)
- Lista de avisos oficiais (confirmados e pendentes) com data, fonte e link.
- Botão "Validar" para avisos pendentes; histórico de atualizações do plano.

### 4.8 Ajustes (apoio mínimo)
- Tempo disponível por dia; dia leve; data da prova (editável com confirmação de fonte oficial).
- Backup/exportar dados; importar dados; apagar conta/dados.
- Nenhuma configuração obrigatória além do essencial.

---

## 5. Requisitos funcionais

| ID | Requisito | Prioridade | Critério de aceite |
|---|---|---|---|
| RF-01 | Cadastro inicial mínimo: nome (opcional), tempo diário, dia leve, data da prova (pré-preenchida com 25/04/2027 como provável) | Must | Usuário chega à tela Hoje em ≤ 2 min |
| RF-02 | Gerar plano do dia com 3–5 atividades, tempo total ≤ tempo disponível | Must | Soma dos tempos ≤ disponibilidade; pelo menos 1 bloco de questões/revisão; atividades têm material/link |
| RF-03 | Tela Hoje exibe atividade atual, progresso e próxima atividade | Must | Uma ação principal evidente; próxima atividade visível após concluir |
| RF-04 | Executar atividade com temporizador e concluir registrando status/tempo/dificuldade | Must | Conclusão atualiza progresso e gera próxima atividade |
| RF-05 | Selecionar questões reais por disciplina/assunto com gabarito e origem | Must | 100% das questões têm `fonte`, `id_prova`, `gabarito`, `status`; questões autorais marcadas como "autoral" |
| RF-06 | Corrigir questão, registrar tentativa, causa de erro e confiança | Must | Tentativa persistida; erro entra na fila D3/D7 |
| RF-07 | Caderno de erros com filtro por disciplina e refazer questões | Must | Lista mostra causa, regra e próxima revisão; refazer atualiza domínio |
| RF-08 | Revisão espaçada (D1, D3, D7, D14, D30) para flashcards e erros | Must | Fila do dia calculada por data de vencimento; concluir reagenda |
| RF-09 | Módulo de redação com contador de 15 linhas, cronômetro, rubrica e cálculo NPD | Should | Cálculo `NC − (4×NE÷TL)` correto; alerta quando NPD < 10; histórico |
| RF-10 | Módulo de TAF com plano semanal e registro de resultados | Should | Checklist semanal; histórico simples; lembretes de segurança |
| RF-11 | Simulados: montar prova (ex.: 80 questões) respeitando pesos do edital, cronometrar, corrigir e gerar relatório | Should | Distribuição de questões configurável por disciplina; placar e lista de erros |
| RF-12 | Motor adaptativo: recalcular prioridades com base em desempenho, atraso, revisões e data da prova | Must | Regras da seção 6 implementadas e explicáveis na interface ("por que hoje") |
| RF-13 | Reagendar atividades não concluídas sem acúmulo explosivo | Must | Nenhuma atividade desaparece; limite diário respeitado; atraso redistribuído no buffer |
| RF-14 | Monitorar fontes oficiais e criar avisos pendentes de validação | Should | Consulta API Cebraspe e DOE-TO; aviso com fonte, data e link; não altera fato confirmado sem validação |
| RF-15 | Validar/descartar avisos e, se confirmado, recalcular cronograma | Should | Ação registrada; versão do cronograma atualizada; fato com status `confirmada` |
| RF-16 | Base de conhecimento navegável em modo consulta (disciplina → assunto → tópico) com prioridade e fonte | Should | Busca simples; sem edição livre de fatos oficiais |
| RF-17 | Biblioteca de materiais com links verificados e status | Could | Links abrem; links com falha aparecem sinalizados |
| RF-18 | Exportar/importar backup dos dados do estudante | Should | Arquivo JSON/CSV legível; restauração íntegra |
| RF-19 | Tela de progresso simples (aderência, acerto por disciplina, redações, TAF) | Could | Uma tela, sem gráficos excessivos |
| RF-20 | Modo offline para estudar atividades já baixadas | Could | Atividade e questões disponíveis sem internet; sincroniza depois |

---

## 6. Regras de decisão (motor pedagógico)

### 6.1 Fila diária (o que estudar hoje)
Ordem de prioridade para montar o dia:
1. **Revisões vencidas** (flashcards e questões erradas) — até 25% do tempo.
2. **Atividades em atraso** da semana corrente — até 40% do tempo.
3. **Conteúdo novo** conforme cronograma e prioridade (peso do edital × incidência × atraso) — restante.
4. **Redação/TAF/simulado** nos dias previstos no cronograma semanal.
5. Se o tempo disponível for menor que o planejado, cortar primeiro conteúdo novo de disciplinas P3 e preservar revisão, questões e TAF.

Fórmula de prioridade da disciplina (baseada no Documento 4):
`Prioridade = 0,50 × peso_edital_norm + 0,35 × incidência_norm + 0,15 × custo_norm`, ajustada por:
- `fator_atraso` (atividades pendentes da disciplina);
- `fator_desempenho` (baixo acerto aumenta prioridade de revisão, não necessariamente de conteúdo novo);
- `fator_proximidade_prova` (reta final aumenta peso de revisão/simulados em relação a conteúdo novo).

### 6.2 Seleção de questões
- Só questões com `status_origem = oficial` ou `autoral` claramente rotulada.
- Priorizar questões de provas Cebraspe A–E (PC-MA 2026 etc.) e, quando disponível, do PCTO.
- Evitar repetir questão já acertada recentemente; questões erradas voltam em D3/D7/D14.
- Intercalar disciplinas na revisão; no simulado, respeitar a distribuição de pesos do edital.

### 6.3 Revisão espaçada (algoritmo simples)
- Acerto fácil e confiança alta: próximo intervalo = dobrar (D1→D3→D7→D14→D30→D60).
- Acerto com dificuldade média: manter intervalo atual.
- Erro ou confiança baixa: reiniciar em D1.
- Item dominado 2 ciclos seguidos: mover para revisão mensal (não excluir).

### 6.4 Reação ao desempenho
- Acerto < 50% em disciplina P1/P2 por 2 semanas: reduzir questões cronometradas, adicionar bloco de teoria/revisão e reexplicar o conceito; registrar gatilho no relatório semanal.
- Acerto ≥ 85% em assunto por 2 revisões: aumentar intervalo e liberar mais espaço para conteúdo novo.
- Redação com NPD estimado < 10: agendar reescrita e reforço de norma culta/estrutura.
- TAF: se resultado estiver > 15% abaixo do índice a 8 semanas da prova, sinalizar risco e sugerir revisão do plano com segurança.

### 6.5 Reagendamento de atrasos
- Atividade não concluída hoje → tentar alocar no primeiro espaço livre da semana; se não couber, empurrar para a semana seguinte **sem** aumentar a carga diária.
- Nunca criar fila superior a 130% do tempo diário disponível; excedente vai para o buffer semanal (domingo leve ou redução de P3).
- Registro de motivo do atraso (saúde, trabalho, imprevisto, dificuldade) para calibrar o plano.

### 6.6 Mudanças de edital/data
- Aviso oficial confirmado → atualizar dados do concurso (ex.: nova data da prova) e recalcular semanas e marcos.
- Retificação de conteúdo → atualizar o mapa de conhecimento e sinalizar tópicos novos/removidos; questões afetadas são marcadas para revisão.
- Sem confirmação, nada muda no plano oficial; apenas aviso visível.

---

## 7. Modelo de dados (conceitual)

| Entidade | Campos principais |
|---|---|
| `Perfil` | id, tempo_diario_min, dia_leve, data_prova (data + status `provável/confirmada`), fase_atual, preferências |
| `EditalItem` | id, disciplina, assunto, subassunto, tópicos, item_edital, pagina, status (`confirmado`, `provável`, `complementar`) |
| `Disciplina` / `Assunto` | id, nome, peso_questoes, peso_pct, prioridade (P1/P2/P3), custo (1–5), pre_requisitos |
| `Recurso` (material) | id, titulo, tipo (lei, prova, video, pdf, plataforma), url, status_link, data_verificacao, disciplina, fonte, rubrica |
| `Questao` | id, id_prova, banca, ano, cargo, disciplina, assunto, subtopico, formato (A–E), enunciado, opcoes (A–E), gabarito, fonte_url, origem (`oficial`/`autoral`), status |
| `Tentativa` | id, questao_id, data_hora, resposta, correta, confianca, causa_erro, tempo_seg |
| `Atividade` | id, tipo (teoria/questoes/revisao/redacao/taf/simulado), disciplina_id, assunto_id, recurso_id, duracao_prevista, status (pendente/em_andamento/concluida/atrasada), ordem, motivo_escolha |
| `SessaoEstudo` | id, atividade_id, inicio, fim, tempo_efetivo, dificuldade_percebida, nota |
| `PlanoDia` / `PlanaSemana` | id, data/semana, atividades[], carga_total, status |
| `Revisao` | id, item_tipo (flashcard/questao/erro), item_id, proxima_data, intervalo_atual, acertos_consecutivos |
| `Erro` | id, questao_id, causa, regra, observacao, proxima_revisao |
| `Redacao` | id, tema, comando, texto, linhas, erros (NE), NC_auto, NPD_estimado, data, rubrica |
| `TAF` | id, data, flexao, abdominal, shuttle_seg, corrida_metros, observacao |
| `Fonte` / `AvisoOficial` | id, titulo, url, tipo, data_publicacao, data_consulta, status (`confirmada`, `provável`, `não confirmada`), evidencia, aviso_pendente |
| `VersaoCronograma` | id, data, motivo, mudancas, horas_realocadas |

---

## 8. Arquitetura técnica sugerida (a decidir com o usuário)

### 8.1 Requisitos técnicos
- **Single-user, local-first:** funciona no celular e no computador; dados no dispositivo (ou servidor pessoal simples).
- **Offline:** atividades e questões do dia disponíveis sem internet.
- **Portabilidade:** exportar/importar JSON/CSV.
- **Simplicidade de manutenção:** uma base de código pequena; poucas dependências; sem backend complexo.
- **Privacidade:** sem telemetria; sem envio de dados a terceiros sem consentimento.

### 8.2 Opções (não decididas)
| Opção | Prós | Contras | Observação |
|---|---|---|---|
| **PWA local-first** (React/Svelte + IndexedDB + service worker) | Instala no celular/desktop; offline; simples de hospedar | Necessita navegador moderno; backup manual | Recomendada para MVP se o usuário quiser algo leve e multiplataforma |
| **App desktop Tauri/Electron + SQLite** | Performance; SQLite robusto; offline nativo | Empacotamento por SO; menos prático no celular | Boa se o foco for computador |
| **Mobile nativo (React Native/Expo)** | Melhor experiência em celular | Mais complexo para MVP; build por plataforma | Considerar se celular for o único dispositivo |
| **Web com backend (FastAPI + SQLite/Postgres)** | Sincronização e acesso de qualquer lugar | Mais infraestrutura, autenticação e custo | Só se houver necessidade real de multiplataforma online |

**Recomendação inicial:** PWA local-first com IndexedDB (ou SQLite via WASM) para o MVP, sem backend; backup/exportação manual; monitor de editais rodando como script/rotina controlada. A escolha final depende de aprovação do usuário (Documento 10, decisões pendentes).

### 8.3 Integrações
- **API Cebraspe:** consulta periódica do evento `pc_to_26_oficial` (edital, retificações, gabaritos).
- **DOE-TO:** verificação das edições recentes por download/extração de texto (validar manualmente).
- **Monitoramento:** tarefa agendada (local ou serviço simples) 1–2x/semana; nunca altera fatos sem validação.
- **Sem scraping de plataformas pagas** sem verificar termos de uso e licenças; questões de terceiros só com autorização.

### 8.4 Política de IA
- IA pode: gerar resumos, explicações e sugestões de estudo **marcadas como geradas**; ajudar a redigir simulados autorais rotulados; sugerir ajustes de cronograma.
- IA **não pode**: criar questões e chamá-las de oficiais; inventar fatos do concurso; alterar dados confirmados sem fonte; substituir gabarito oficial.
- Toda saída de IA exibida ao estudante deve ter selo "gerado por IA — não é fonte oficial".

---

## 9. Requisitos não funcionais

| Categoria | Requisito |
|---|---|
| Simplicidade | Tela Hoje com no máximo 3 blocos visuais; uma ação primária; menos de 2 minutos para começar a estudar |
| Desempenho | Abrir o app e exibir o dia em < 2 s em celular médio; navegação offline |
| Acessibilidade | Contraste adequado, fonte ≥ 16 px, botões ≥ 44 px, suporte a leitor de tela, sem dependência de cor |
| Privacidade/LGPD | Mínimo de dados pessoais; armazenamento local; consentimento explícito para qualquer envio; exportação e exclusão |
| Confiabilidade | Backup automático local; recuperação de dados; registro de versão do cronograma |
| Manutenibilidade | Dados de conteúdo separados do código (CSV/JSON); testes para o motor de decisão e cálculo do NPD |
| Auditabilidade | Toda atividade mostra o "por que hoje"; toda questão mostra fonte e gabarito; toda mudança de plano registrada |
| Atualização | Conteúdo oficial versionado; links verificados periodicamente; avisos pendentes de validação |

---

## 10. Critérios de aceitação do MVP (após aprovação)

1. O estudante consegue abrir o app e ver **a atividade de hoje** com disciplina, assunto, tempo, material e botão Iniciar.
2. Concluir uma atividade atualiza o progresso e mostra a **próxima atividade**.
3. O app resolve questões reais com gabarito, registra erros e os reagenda em D3/D7.
4. O cronograma de 17 semanas está carregado, com pesos do edital e marcos oficiais prováveis.
5. O motor adaptativo respeita as regras da seção 6 e explica a escolha do dia.
6. O módulo de redação calcula corretamente o NPD e respeita o limite de 15 linhas.
7. O módulo de TAF registra os quatro testes e mostra evolução simples.
8. Um aviso oficial pode ser registrado, validado e, se confirmado, altera o cronograma com registro de versão.
9. Backup/exportação funciona e restaura os dados.
10. Testes automatizados cobrem: cálculo do NPD, seleção de questões, fila de revisão, reagendamento e prioridade.

---

## 11. Roadmap sugerido (somente após aprovação explícita)

| Etapa | Entrega | Duração estimada |
|---|---|---|
| 0. Aprovação e decisões | Plataforma, escopo do MVP, uso de IA, licenças de questões | 1 conversa |
| 1. Base de conteúdo | Importar mapa de conhecimento, cronograma, questões PC-MA, materiais verificados | 1–2 semanas |
| 2. Núcleo do app | Tela Hoje, Atividade, Questões, Revisão, persistência local | 2–3 semanas |
| 3. Módulos | Redação, TAF, simulados | 1–2 semanas |
| 4. Inteligência | Motor adaptativo, explicação "por que hoje", monitor de editais | 1–2 semanas |
| 5. Qualidade | Testes, acessibilidade, backup, piloto com o estudante | 1 semana |

*(Prazos ilustrativos, a confirmar no planejamento de desenvolvimento.)*

---

## 12. Decisões que dependem de aprovação do usuário

1. **Plataforma do MVP:** PWA local-first (recomendada) / app desktop / mobile nativo / web com backend.
2. **Escopo do MVP:** começar com Hoje + Atividade + Questões + Revisão + Redação + TAF, ou incluir simulados/monitor de editais desde o início.
3. **Uso de IA:** permitir resumos/explicações geradas (com selo) ou manter o app 100% baseado em conteúdo verificados.
4. **Questões de plataformas pagas:** usar apenas provas oficiais Cebraspe e questões autorais, ou avaliar assinatura de plataforma (requer verificação de termos).
5. **Monitoramento automático:** rotina local agendada ou serviço em nuvem (implica custo/privacidade).
6. **Início do desenvolvimento:** somente após aprovação explícita, conforme instrução do projeto.

---

## 13. Referências

- Documentos 1–8 desta pesquisa (especialmente 3, 4, 6 e 7).
- Edital PCTO (F01): itens 8, 9, 11, 12, 13, 15, 19.2 e Anexo I.
- Dados: `pesquisa/dados/` (questões, incidência, cronograma, materiais, normas).
