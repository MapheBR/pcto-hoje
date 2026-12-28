# PCTO Hoje — aplicativo de preparação (Oficial Investigador / PC-TO)

**App online:** https://maphebr.github.io/pcto-hoje/  
**Repositório:** https://github.com/MapheBR/pcto-hoje

Aplicativo **local-first (PWA)** que responde "o que eu preciso fazer hoje?" e acompanha o plano de 17 semanas até a prova (25/04/2027, provável), com base nos Documentos 1–10 de `pesquisa/documentos/` e em fontes oficiais verificadas.

## Como abrir

Não abra `index.html` diretamente (`file://`); use um servidor local:

```powershell
cd "C:\Users\Suporte Tecnova\Desktop\PCTO"
python -m http.server 8765 --directory app
```

Depois acesse **http://localhost:8765/index.html** (ou dê dois cliques em `app\iniciar.bat`). Para instalar como app no Chrome/Edge: menu → "Instalar PCTO Hoje". O service worker (`pcto-hoje-v23`) mantém o app disponível offline após a primeira carga.

## O que já funciona

- **Experiência no computador:** sidebar fixa (Estudar · Planejar · Apoio), barra inferior oculta em telas ≥900px e coluna lateral na tela Hoje em ≥1240px. No quiz: A–E selecionam, Enter confirma/avança, ←/→ navegam no simulado.
- **Apostila PCTO (teoria própria):** 12 disciplinas, **123 tópicos** — um por tópico do item 19.2 do edital (mesma numeração de `data/trilha.json`). Cada tópico tem texto didático, pontos-chave e **fonte oficial** (link verificado). Acesso pela sidebar, por Mais, pelo Mapa de conteúdo e por cada atividade de teoria ("Abrir teoria").
- **Meu concurso (foco exclusivo em Oficial Investigador):** 323 vagas, R$ 7.917,97, 40h, taxa R$ 220,00, inscrição provável 11/01–01/02/2027, requisitos, reservas, distribuição das 80 questões, regras da objetiva e da discursiva (NPD), tabela do TAF, etapas, cronograma provável do Anexo I, desempate, links oficiais e alerta para não misturar com Delegado/Perito.
- **Hoje e plano diário:** 17 semanas (28/12/2026–25/04/2027), 253 h; 1.095 questões regulares + 380 em simulados; 24 redações com tema definido; dia leve no domingo. A tela Hoje mostra a atividade atual em destaque, a próxima atividade, o plano completo em accordion e a explicação "Por que hoje?".
- **Cronograma completo:** as 17 semanas com foco, questões, **o que fazer na redação** (tema, 15 linhas, 35 min, rubrica e NPD), rotina de TAF e atividades de cada dia.
- **Rotina TAF personalizada:** flexões e abdominais **todos os dias** (5–8 min; inclusive domingo, com lembrete) e **corrida apenas 1x por semana, na quarta** (30 min nas semanas 1–5; 35 min nas semanas 6–17). Índices oficiais: 25/20; 35/28; 12/14 s; 2.200/1.800 m. Registro de resultados e comparação opcional por sexo.
- **Questões (156 no total):**
  - **132 oficiais do Cebraspe** (gabaritos oficiais): 81 A–E da PC-MA 2026 — Oficial Investigador (preliminares) + 27 A–E da PC-CE 2025 — Delegado (definitivos, conteúdo compatível) + 19 A–D da CBM-TO 2022 — Cargo 1 + 4 A–D da CBM-TO 2021 — Cargo 1 + **1 A–E da PC-MA 2026 — Delegado** (Marco Civil da Internet, mesma banca/evento, gabarito definitivo).
  - **24 questões autorais identificadas**, com gabarito comentado: Legislação Especial 10, Estatística 6 e Informática 8. Aparecem com o selo **“Autoral (não oficial)”** e comentário ao confirmar; não são questões oficiais.
  - As questões da CBM-TO têm 4 alternativas (A–D) e são marcadas como prova análoga (o PCTO usa A–E). As atividades de questões começam pelo tópico estudado no dia e completam com a disciplina. O simulado geral prioriza oficiais A–E e pode ser geral (pesos do edital) ou só disciplinas já estudadas.
  - **Alerta de atualização legislativa:** a questão `pcma26-77` (PC-MA 2026, segurança pública) foi aplicada antes da EC 142/2026 e traz nota explicando que a Polícia Ferroviária Federal foi revogada e que o art. 144 vigente inclui polícias penais/municipais e o Susp (art. 144-A).
- **Diagnóstico e reforço adaptativo:** diagnóstico de 20 questões A–E pelos pesos do edital, salvo em `state.diagnostico`; quando o acerto recente fica abaixo de 50% (≥5 tentativas), o app substitui uma teoria do dia por um bloco de questões de reforço da disciplina e explica o motivo em "Por que hoje?".
- **Revisão espaçada:** teoria concluída e questões erradas entram em D1/D3/D7/D14/D30; avaliação difícil/ok/fácil reagenda. O caderno de erros permite refazer questões e classificar a causa.
- **Redação com correção assistida:** 10 temas de treino (não oficiais) distribuídos nas 24 redações; contador de linhas; **relatório automático heurístico** (linhas, palavras, frases, média de palavras/frase, termos do tema encontrados, categorias de conectivos, 1ª pessoa, informalidade, clichês, repetições, referência normativa e frases longas); **guia da rubrica 0–4**; autoavaliação em 5 critérios; cálculo `NPD = NC − (4×NE÷TL)`; histórico; botão "Copiar texto + relatório" para enviar a correção humana.
- **Materiais de estudo:** 58 recursos em 14 grupos — **57 links verificados (HTTP 200) + 1 de acesso manual (IBGE, HTTP 403)**. Inclui Leis 3.461/2019 e 4.653/2025 (PDFs ALETO), **MRPR — 3ª edição (PDF oficial do Portal da Legislação da Presidência)** e página de serviço gov.br, provas Cebraspe, EV.G, Curso em Vídeo, Khan Academy, Professor Noslen, Dizer o Direito, CERT.br/NIC.br/CGI.br/ANPD/BCB, CFC, MDHC, SSP-TO, portais do Tocantins e plataformas de questões.
- **Resumos essenciais:** 12 disciplinas (itens essenciais, como a banca costuma cobrar, palavras-chave), exibidos na atividade de teoria e no Mapa de conteúdo; resumos/anotações do aluno ficam vinculados ao tópico (`state.resumos`).
- **Outras telas:** Evolução (aderência, horas, acerto, redações/NPD, tempo por disciplina), Avisos oficiais (monitor Cebraspe + validação), Mapa de conteúdo (12 disciplinas, 123 tópicos com link para a apostila e materiais), Ajustes e backup (exportar/importar JSON, resetar).

## Dados, scripts e fontes

- `data/plano.json` — plano diário (versão `2026-12-28-v7`), gerado por `scripts/build_data.py`.
- `data/questoes.json` — 156 questões: 132 oficiais + 24 autorais identificadas.
- `data/trilha.json` — 12 disciplinas, 123 tópicos (item 19.2), materiais e links.
- `data/apostila.json` — 12 capítulos, 123 seções (uma por tópico), gerado por `scripts/build_apostila.py`.
- `data/materiais.json` — 58 recursos (57 verificados + 1 manual), gerado por `scripts/build_materiais.py`; checagem por `scripts/check_materiais_urls.py`.
- `data/resumos.json` — resumos essenciais das 12 disciplinas, gerado por `scripts/build_resumos.py`.
- `data/concurso.json` — guia-resumo do cargo (tela "Meu concurso").
- `data/redacao_temas.json` — 10 temas de treino (não são previsão oficial).
- `data/avisos.json` — avisos oficiais iniciais (28/12/2026).
- `scripts/build_autorais.py` — gera `pesquisa/dados/autorais_pcto_questoes.json` (24 questões autorais A–E com comentário).
- `scripts/verificar_apostila.py` — baixa as 33 URLs de fonte da apostila, testa 30 delas com trechos-âncora e verifica 6 leis de 2025/2026; grava `pesquisa/dados/verificacao_apostila.json`.
- `scripts/auditar_2026.py` — baixa textos oficiais do Planalto para `pesquisa/fontes-primarias/legislacao/` e destaca alterações recentes.
- `scripts/monitor_oficial.py` — monitora a API do Cebraspe e adiciona novos arquivos/retificações como avisos pendentes (nada muda no plano sem validação).

## Decisões e limites (honestos)

- **Plataforma:** PWA local-first (HTML/CSS/JS sem dependências externas; `localStorage`). Sem backend, sem sincronização entre dispositivos e sem IA generativa; use exportar/importar backup.
- **Apostila:** é material de apoio próprio (elaborado pela equipe em 28/12/2026), não é cópia de apostila comercial e não substitui a lei seca, o edital ou os materiais oficiais. Em caso de divergência, prevalecem as fontes oficiais indicadas.
- **Legislação:** a apostila foi revisada com os textos do Planalto/ALETO vigentes em 28/12/2026, incluindo EC 142/2026, Leis 15.245/2025, 15.358/2026, 15.383/2026, 15.384/2026, 15.410/2026 e 15.438/2026. Leis e jurisprudência mudam: confira a redação vigente antes da prova.
- **Cobertura do banco:** oficiais por disciplina — Penal 27, CPP 14, Constitucional 12, Administrativo 10, LP 20, Informática 13, MRL 10, Estatística 4, Legislação Especial 2, História/TO 9, Contabilidade 6, Direitos Humanos 5. Onde o banco oficial é curto (Estatística, Legislação Especial e parte de Informática), há questões autorais identificadas; **não são questões oficiais** e não há prova oficial do PCTO antes de 25/04/2027.
- **Correção de redação:** a análise automática é heurística (conta linhas, palavras, conectivos e marcas linguísticas); não avalia conteúdo, coerência semântica ou adequação como um examinador humano. A correção humana pode ser feita pelo botão "Copiar texto + relatório".
- **Datas:** o cronograma segue as datas prováveis do Anexo I; alterar a data da prova em Ajustes afeta contagem/modo pós-prova, mas não recompõe automaticamente as 17 semanas.
- **Monitoramento:** roda como script local (não em nuvem). A API do Cebraspe é consultada; DOE-TO e demais fontes devem ser conferidas manualmente nos links dos Avisos.
- **IBGE:** acesso automatizado retorna HTTP 403; o link permanece como acesso manual.

## Verificações desta versão (28/12/2026)

- `node --check` sem erros em `js/app.js`, `js/engine.js`, `js/store.js`, `js/icons.js` e `sw.js`.
- Dados: 17 semanas somando `horas_previstas`; IDs únicos; 156 questões (132 oficiais + 24 autorais) com gabaritos; 123 tópicos na apostila e na trilha; 58 materiais (57 verificados + 1 manual); 12 resumos.
- Procedência da apostila (`verificar_apostila.py`): **32/33 URLs HTTP 200** + 1 acesso manual (IBGE 403); **30 fontes com trechos-âncora OK, 0 para revisar**; 2 páginas institucionais genéricas (governo do TO e Naturatins) sem trecho-âncora; **6/6 leis de 2025/2026 OK**.
- Materiais: 57 URLs verificadas (HTTP 200) + IBGE manual (403).
- Navegador (desktop, cache/SW limpos): Hoje, atividade de teoria com "Abrir teoria", Apostila (12 capítulos/123 seções, chips compactos, abertura por tópico), Mapa de conteúdo com link para a apostila, Questões (156/132/24), Redação (relatório ao digitar, rubrica sem recarregar, NPD ao vivo, salvar, histórico e "Copiar texto + relatório"), Materiais e demais telas; **0 erros de console**.
- Service worker `pcto-hoje-v23` com `data/apostila.json` no cache e instalação com `cache: 'reload'`. Quando o navegador bloqueia a cópia automática, o botão "Copiar texto + relatório" abre uma caixa com o texto selecionável para cópia manual (testado no navegador).

## Próximos passos possíveis

1. Acompanhar o monitor oficial (API Cebraspe + DOE-TO) até a prova; a prova do PCTO (25/04/2027) permitirá ampliar o banco oficial com itens do próprio certame.
2. Se desejado, agendar o `monitor_oficial.py` no Task Scheduler do Windows.
3. Para correção humana estruturada, criar um fluxo de envio do relatório para professor/colega (hoje o botão copia texto + relatório).
4. Se quiser sincronização entre celular e computador, evoluir para backend leve (exige decisão de arquitetura/privacidade).
