# Documento 5 — Biblioteca de Materiais

**Cargo:** Oficial Investigador de Polícia Civil — PC/TO
**Data de verificação:** 28/12/2026
**Critério:** só entra neste documento como **link verificado** o recurso cuja URL respondeu HTTP 200 e cujo conteúdo foi confirmado nesta sessão (ou cujo download oficial foi concluído e aberto). Links que falharam aparecem em seção própria e **não** são recomendados como se estivessem válidos.

---

## 1. Como a biblioteca foi montada

1. **Prioridade 1 — fontes normativas oficiais:** textos compilados do Planalto (29 normas baixadas, HTTP 200, extração de texto e verificação de marcadores de alteração) e ALETO (Lei 4.653/2025).
2. **Prioridade 2 — documentos da banca:** editais, provas, gabaritos e padrões de resposta oficiais do Cebraspe (download concluído, PDFs abertos com PyMuPDF).
3. **Prioridade 3 — portais institucionais:** páginas oficiais de consulta (CFC, Banco Central, ANPD, NIC.br, CGI.br, MDHC, CFP, IPHAN, Naturatins, Governo do TO).
4. **Prioridade 4 — plataformas de questões e cursos:** apenas portais com homepage acessível; planos, preços e cobertura **não** foram auditados nesta sessão.

**Rubrica (1–5):** Aderência ao edital; Atualidade; Autoridade; Acessibilidade (link gratuito e estável); Qualidade didática; Cobertura; Risco de desatualização (quanto maior a nota, menor o risco). Média aritmética simples. Classificação: **Aprovado** (média ≥ 4,0 e nenhum item < 3); **Aprovado com ressalva** (média ≥ 3,0); **Não recomendado** (média < 3,0 ou risco alto).

---

## 2. Fontes normativas primárias verificadas

### 2.1 Legislação federal — Planalto (29 textos, todos HTTP 200 em 28/12/2026)

Arquivos HTML/texto em `pesquisa/fontes-primarias/legislacao/`; metadados em `pesquisa/dados/legislacao_federal_verificacao.json`.

| Norma | Tema no edital | URL oficial | Rubrica (média) | Classificação | Observação de verificação |
|---|---|---|---|---|---|
| Constituição Federal de 1988 | Direito Constitucional; DH; base geral | https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm | 5,0 | Aprovado | Texto compilado; marcadores de EC até 2026; conferir redação vigente |
| Código Penal (DL 2.848/1940) | Direito Penal | https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm | 5,0 | Aprovado | Compilado; muitas alterações recentes (2024–2026) |
| Código de Processo Penal (DL 3.689/1941) | Processual Penal | https://www.planalto.gov.br/ccivil_03/decreto-lei/del3689compilado.htm | 5,0 | Aprovado | Inclui pacote anticrime e cadeia de custódia |
| Lei 7.716/1989 (racismo) | Penal — item 9 | https://www.planalto.gov.br/ccivil_03/leis/l7716.htm | 5,0 | Aprovado | Verificar alterações da Lei 14.532/2023 |
| Lei 7.960/1989 (prisão temporária) | CPP — item 6 | https://www.planalto.gov.br/ccivil_03/leis/l7960.htm | 5,0 | Aprovado | — |
| Lei 8.069/1990 (ECA) | Penal — item 12 | https://www.planalto.gov.br/ccivil_03/leis/l8069.htm | 5,0 | Aprovado | Inclui infiltração virtual |
| Lei 8.072/1990 (crimes hediondos) | Penal — item 8 | https://www.planalto.gov.br/ccivil_03/leis/l8072.htm | 5,0 | Aprovado | — |
| Lei 8.429/1992 (improbidade) | Direito Administrativo | https://www.planalto.gov.br/ccivil_03/leis/l8429.htm | 5,0 | Aprovado | Alterada pela Lei 14.230/2021 |
| Lei 9.099/1995 (JECRIM) | CPP — item 7 | https://www.planalto.gov.br/ccivil_03/leis/l9099.htm | 5,0 | Aprovado | — |
| Lei 9.455/1997 (tortura) | Penal — item 11 | https://www.planalto.gov.br/ccivil_03/leis/l9455.htm | 5,0 | Aprovado | — |
| Lei 9.503/1997 (CTB) | Penal — item 14 | https://www.planalto.gov.br/ccivil_03/leis/l9503compilado.htm | 5,0 | Aprovado | — |
| Lei 9.605/1998 (crimes ambientais) | Penal — item 18 | https://www.planalto.gov.br/ccivil_03/leis/l9605.htm | 5,0 | Aprovado | — |
| Lei 9.784/1999 (processo administrativo federal) | Direito Administrativo | https://www.planalto.gov.br/ccivil_03/leis/l9784.htm | 5,0 | Aprovado | Conferir se o edital exige lei estadual equivalente |
| Lei 10.826/2003 (Estatuto do Desarmamento) | Penal — item 19 | https://www.planalto.gov.br/ccivil_03/leis/2003/l10.826.htm | 5,0 | Aprovado | — |
| Lei 11.340/2006 (Maria da Penha) | Penal — item 15 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11340.htm | 5,0 | Aprovado | — |
| Lei 11.343/2006 (drogas) | Penal — item 16 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11343.htm | 5,0 | Aprovado | Inclui alterações do Pacote Anticrime |
| Lei 12.737/2012 (delitos informáticos) | Informática — item 12 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12737.htm | 5,0 | Aprovado | — |
| Lei 12.830/2013 (investigação criminal) | CPP — item 8 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12830.htm | 5,0 | Aprovado | — |
| Lei 12.850/2013 (organizações criminosas) | Penal — item 13 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12850.htm | 5,0 | Aprovado | — |
| Lei 12.852/2013 (Estatuto da Juventude) | Penal — item 20 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12852.htm | 5,0 | Aprovado | — |
| Lei 12.965/2014 (Marco Civil da Internet) | Informática — item 12 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm | 5,0 | Aprovado | — |
| Lei 13.709/2018 (LGPD) | Informática — item 12 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | 5,0 | Aprovado | Verificar atualizações (ANPD) |
| Lei 13.869/2019 (abuso de autoridade) | Penal — item 10 | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13869.htm | 5,0 | Aprovado | — |
| Lei 14.133/2021 (licitações e contratos) | Direito Administrativo | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm | 5,0 | Aprovado | — |
| Lei 14.344/2022 (violência doméstica contra criança/adolescente) | Penal — item 17 | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14344.htm | 5,0 | Aprovado | — |
| Lei 14.735/2023 (LONPC) | Legislação Especial — item 2 | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14735.htm | 5,0 | Aprovado | Lei nacional estruturante das polícias civis |
| Decreto 8.771/2016 (regulamenta o Marco Civil) | Informática — item 12 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm | 5,0 | Aprovado | — |
| Decreto 11.491/2023 (Convenção de Budapeste) | Informática — item 12 | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11491.htm | 5,0 | Aprovado | — |
| Decreto 7.037/2009 (PNDH-3) | Direitos Humanos — item 6 | https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/decreto/d7037.htm | 5,0 | Aprovado | Programa Nacional de Direitos Humanos |

**Alerta de atualidade:** os textos do Planalto são compilados e trazem marcadores de alterações (ex.: CP com referências a leis de 2026; CF com Emendas Constitucionais até 2026). Antes da prova, reler a versão vigente e observar os itens 18.32–18.33.1 do edital: alterações legislativas vigentes até a publicação do edital podem ser cobradas ainda que fora do item 19; legislação não vigente pode ser cobrada se explicitada; a jurisprudência dos tribunais superiores limita-se à publicada até 30 dias antes da prova.

### 2.2 Legislação estadual do Tocantins

| Norma | Tema | URL | Status de verificação | Rubrica | Classificação |
|---|---|---|---|---|---|
| Lei Estadual 4.653/2025 | Legislação Especial — adaptação à LONPC; criação do cargo de Oficial Investigador | https://www.al.to.leg.br/arquivos/lei_4653-2025_74383.PDF | PDF oficial ALETO aberto (HTTP 200; 333.604 bytes); notícia oficial do Governo TO (14/04/2025) | 4,8 | Aprovado |
| Lei Estadual 3.461/2019 | Legislação Especial — Estatuto dos Servidores da Polícia Civil do TO | Link oficial não localizado/verificado nesta sessão | **Não verificado diretamente** — texto amplamente referido no edital e no DOE; ver Documento 10 | 4,5 (potencial) | Aprovado com ressalva (link pendente) |
| Legislação administrativa estadual aplicável (processo administrativo, servidores) | Direito Administrativo | Não verificada nesta sessão | Pendente de identificação da lei exigida | — | Pendente |

> **Nota:** a Lei 4.653/2025 altera a Lei 3.461/2019, a Lei 3.195/2017, a Lei 1.650/2005 e a Lei 1.545/2004, conforme ementa oficial do PDF do ALETO. A leitura conjunta das leis estaduais é necessária.

### 2.3 Documentos oficiais do certame e da banca

| Material | URL | Verificação | Rubrica | Classificação |
|---|---|---|---|---|
| Edital PCTO Oficial Investigador (PDF, 68 pp.) | https://cdn.cebraspe.org.br/concursos/pc_to_26_oficial/arquivos/9AA639E159051A4D037572AAB72400EC68C7C5BBDA6A371FFE7E92A2FFC723B6.pdf | Baixado e extraído (68 pp.) | 5,0 | Aprovado |
| DOE-TO nº 7.206, de 18/12/2026 (Suplemento) | https://doe.to.gov.br/diario/5854/download | Baixado (111 pp.); texto extraído | 5,0 | Aprovado |
| API do evento PCTO Oficial | https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial | HTTP 200; snapshot salvo | 5,0 | Aprovado |
| Portal do concurso PCTO Oficial | https://www.cebraspe.org.br/concursos/pc_to_26_oficial | HTTP 200 (SPA) | 5,0 | Aprovado |
| Prova PC-MA 2026 — Oficial Investigador (objetiva G1, G2; gabaritos; discursiva; padrão) | https://www.cebraspe.org.br/concursos/pc_ma_26_investigador | 8 PDFs baixados e extraídos | 4,8 | Aprovado (analogia) |
| Prova PC-CE 2025 — Delegado (objetiva, gabarito, discursiva, padrão) | https://www.cebraspe.org.br/concursos/pc_ce_25_delegado | PDFs baixados | 4,5 | Aprovado com ressalva (outro cargo) |
| Prova PC-AL 2026 — Agente/Escrivão (objetiva C/E, discursiva, padrão) | https://www.cebraspe.org.br/concursos/pc_al_26 | PDFs baixados | 4,3 | Aprovado com ressalva (outro cargo; formato C/E) |
| Prova PC-DF 2026 — Delegado (objetiva C/E, discursiva, padrão) | https://www.cebraspe.org.br/concursos/pc_df_26_delegado | PDFs baixados | 4,3 | Aprovado com ressalva (outro cargo) |
| Prova PF 2025 — Cargo 2 (objetiva C/E, discursiva, padrão) | https://www.cebraspe.org.br/concursos/pf_25 | PDFs baixados | 4,2 | Aprovado com ressalva (outro cargo) |
| Prova CBM-TO 2022 — Cargo 1 (objetiva A–E, edital) | https://www.cebraspe.org.br/concursos/cbm_to_22 | PDFs baixados | 4,0 | Aprovado com ressalva (outro cargo) |

---

## 3. Portais institucionais e plataformas (verificação de homepage em 28/12/2026)

| Recurso | URL | HTTP | Título/observação | Situação |
|---|---|---:|---|---|
| Cebraspe | https://www.cebraspe.org.br/ | 200 | Portal da banca | Aprovado |
| Governo do Tocantins | https://www.to.gov.br/ | 200 | Portal oficial | Aprovado |
| ALETO | https://www.al.to.leg.br/ | 200 | Assembleia Legislativa do TO | Aprovado |
| DOE-TO | https://doe.to.gov.br/ | 403 (homepage) | Download por `/diario/<id>/download` funciona (usado nesta pesquisa) | Acessível via rota de download; monitorar |
| IBGE | https://www.ibge.gov.br/ | 403 | Bloqueio de bot/Cloudflare no acesso automatizado; consulta manual possível | Verificação automatizada limitada |
| Naturatins | https://naturatins.to.gov.br/ | 200 | Instituto Natureza do Tocantins | Aprovado |
| IPHAN | https://www.gov.br/iphan/pt-br | 200 | Patrimônio histórico | Aprovado |
| CFC | https://cfc.org.br/ | 200 | Conselho Federal de Contabilidade | Aprovado |
| Banco Central | https://www.bcb.gov.br/ | 200 | Criptoativos e normas | Aprovado |
| ANPD | https://www.gov.br/anpd/pt-br | 200 | Proteção de dados | Aprovado |
| NIC.br | https://www.nic.br/ | 200 | Internet no Brasil | Aprovado |
| CGI.br | https://www.cgi.br/ | 200 | Comitê Gestor da Internet | Aprovado |
| MDHC | https://www.gov.br/mdh/pt-br | 200 | Direitos Humanos | Aprovado |
| CFP | https://site.cfp.org.br/ | 200 | Resoluções de avaliação psicológica | Aprovado |
| Tec Concursos | https://www.tecconcursos.com.br/ | 200 | Plataforma de questões (pago/gratuito não auditado) | Aprovado com ressalva |
| Gran Cursos Online | https://www.grancursosonline.com.br/ | 200 | Cursos e questões (pago/gratuito não auditado) | Aprovado com ressalva |
| Estratégia Concursos | https://www.estrategiaconcursos.com.br/ | 200 | Cursos e questões (pago/gratuito não auditado) | Aprovado com ressalva |
| Qconcursos | https://www.qconcursos.com/ | 403 | Bloqueio automatizado; notícia do blog acessível via busca | Verificação automatizada limitada |

**Links que falharam / não usar como referência validada:**
- `https://www.gov.br/escolavirtual/pt-br` — HTTP 404 (endereço testado não existe ou mudou).
- `https://www.gov.br/planalto/pt-br/assessoria-de-imprensa/publicacoes/manual-de-redacao-da-presidencia-da-republica` — HTTP 404. O conteúdo do Manual de Redação da Presidência da República (MRPR) é exigido no edital, mas o link direto da edição vigente não foi validado; consultar a página oficial da Presidência da República antes de usar.
- `https://www.ibge.gov.br/` e `https://www.qconcursos.com/` — HTTP 403 para requisição automatizada; podem funcionar em navegador.
- Cursos gratuitos específicos de videoaula: não foram verificados nesta rodada; não há link recomendado.

---

## 4. Avaliação por disciplina e kit mínimo inicial

O kit mínimo prioriza **fontes oficiais + prova análoga comentada + banco de questões verificado + revisão**. Materiais pagos de plataformas não foram contratados nem avaliados quanto a preço; a decisão de assinar é do usuário.

| Disciplina | O que estudar primeiro | Material principal verificado | Apoio verificado | Questões | Tempo estimado (total) | Profundidade |
|---|---|---|---|---|---|---|
| Informática (17 Q) | Windows, Office 365, redes/internet, segurança, evidências digitais, OSINT, IA, criptoativos, legislação | Edital + textos do Planalto (Marco Civil, LGPD, Lei 12.737/2012, Decreto 8.771/2016, Decreto 11.491/2023) | Prova PC-MA 2026 Q11–Q22 (12 questões A–E) + portal NIC.br/CGI.br | PC-MA 2026 (Q11–22) e questões Cebraspe A–E | 38 h | 3 |
| Língua Portuguesa (10 Q) | Interpretação, coesão, morfossintaxe, reescrita, MRPR | Edital + textos oficiais | Prova PC-MA 2026 Q1–Q10 + padrões de resposta oficiais (PC-MA/PC-AL/PC-DF) | PC-MA 2026 (Q1–10) | 28 h | 3 |
| Matemática e RL (10 Q) | Razões/proporções, equações, contagem, probabilidade, lógica proposicional e de 1ª ordem | Edital | Prova PC-MA 2026 Q23–Q28 | PC-MA 2026 (Q23–28) | 24 h | 3 |
| Direito Penal (5 Q + leis especiais) | Parte geral, crimes em espécie, 20 blocos de leis penais | CP + 16 leis especiais do Planalto (links na seção 2.1) | Prova PC-MA 2026 Q46–Q55 e Q80–Q86 (leis especiais) | PC-MA 2026 (16 questões remapeadas) | 22 h | 3 |
| Direito Processual Penal (5 Q) | Inquérito, prova, prisões, cautelares, JECRIM | CPP + Lei 7.960/1989 + Lei 9.099/1995 + Lei 12.830/2013 | Prova PC-MA 2026 Q56–Q63 + Q87 | PC-MA 2026 (9 questões) | 15 h | 3 |
| Direito Constitucional (5 Q) | Direitos e garantias, administração pública, segurança pública, organização do Estado | CF/1988 (Planalto) | Prova PC-MA 2026 Q72–Q79 | PC-MA 2026 (7 questões em escopo) | 15 h | 3 |
| Contabilidade Geral (5 Q) | Patrimônio, fatos, contas, escrituração, BP, DRE | Edital + NBCs/CFC (portal CFC) | Prova PC-MA 2026 Q29–Q34 | PC-MA 2026 (6 questões) | 13 h | 3 |
| Estatística (5 Q) | Descritiva, probabilidade, amostragem | Edital | Prova PC-MA 2026 Q35–Q38 | PC-MA 2026 (4 questões) | 12 h | 3 |
| Direito Administrativo (5 Q) | Atos, poderes, responsabilidade, licitações, improbidade | Lei 8.429/1992, Lei 9.784/1999, Lei 14.133/2021 (Planalto) | Prova PC-MA 2026 Q66–Q71 (excluindo lei estadual do MA) | PC-MA 2026 (5 questões) | 13 h | 3 |
| Direitos Humanos (5 Q) | Teoria geral, sistemas, DH na CF, segurança pública e DH, PNDH-3 | CF/1988 + Decreto 7.037/2009 (Planalto) | Prova PC-MA 2026 Q88–Q92 + portal MDHC | PC-MA 2026 (5 questões) | 9 h | 2 |
| Legislação Especial (4 Q) | LONPC, Lei 4.653/2025, Lei 3.461/2019 | Lei 14.735/2023 (Planalto) + Lei 4.653/2025 (ALETO) | Lei 3.461/2019 (link a validar) | PC-MA 2026 Q65 (LONPC) | 9 h | 3 |
| História e Geografia do TO (4 Q) | Formação, criação, território, natureza, economia, atualidades | Fontes oficiais (Governo TO, ALETO, Naturatins, IPHAN) — portal IBGE com acesso automatizado bloqueado | Leituras periódicas de notícias oficiais | Sem prova PC-TO; usar questões de bancos sobre TO somente se originais/identificadas | 9 h | 2 |

**Carga total de disciplinas:** 207 h; somam-se 14 h de redação, 18 h de TAF e 14 h de simulados = **253 h efetivas** (ver Documento 7).

---

## 5. Onde estudar cada bloco — orientação prática

### 5.1 Fontes normativas (gratuitas e de maior autoridade)
- **Leis federais:** usar sempre o texto compilado do Planalto (links na seção 2.1), conferindo a redação vigente e as notas de alteração.
- **Leis estaduais do TO:** Lei 4.653/2025 no PDF do ALETO; Lei 3.461/2019 precisa de link oficial validado; consultar também o DOE-TO para alterações.
- **CF/1988:** ler os títulos e artigos indicados no Documento 3 diretamente no Planalto; usar índice por título para navegar.

### 5.2 Provas e questões
- **Banco inicial:** 100 questões da PC-MA 2026 (Oficial Investigador) com gabaritos oficiais preliminares, em `pesquisa/dados/questoes_mapeadas.csv` e `pcma26_questoes_classificadas.json`.
- **Outras provas Cebraspe A–E:** PC-CE 2025 (Delegado, 100 Q) e CBM-TO 2022 (cargo 1, 50 Q) — usar com a ressalva de cargos distintos.
- **Plataformas:** Tec Concursos, Gran Cursos Online e Estratégia Concursos têm homepages acessíveis (HTTP 200), mas planos, preços e acervo não foram auditados. Qconcursos bloqueou acesso automatizado (HTTP 403). Não há contratação recomendada sem avaliação do usuário.

### 5.3 Videoaulas e cursos gratuitos
- Não foi possível verificar, nesta sessão, URLs específicas de cursos gratuitos (Escola Virtual de Governo retornou 404 no endereço testado; YouTube e plataformas não foram auditados).
- **Recomendação:** a próxima etapa deve verificar canais/cursos gratuitos específicos por disciplina, registrando URL, data e status, antes de incluí-los no sistema. Até lá, o kit mínimo usa texto oficial + prova + questões.

### 5.4 Redação e discursiva
- **Padrões oficiais de resposta verificados:** PC-MA 2026 (tema câmeras corporais), PC-AL 2026 (tema fraudes digitais contra idosos), PC-CE 2025, PC-DF 2026, PF 2025 (Contabilidade), CBM-TO 2022/2021, FUB 2022 e SEDUC-AL 2026 (amostras de estilo).
- **MRPR:** conteúdo exigido no item 19.2 (item 7 de Língua Portuguesa); o link direto testado retornou 404. Consultar a edição vigente na página oficial da Presidência da República antes de baixar ou indicar aos alunos.
- **Regra do PCTO:** treinar redações de até 15 linhas, com foco em conteúdo, estrutura e norma culta; avaliar com a fórmula `NPD = NC − (4×NE÷TL)`.

### 5.5 TAF
- Material verificado: o próprio edital (item 11 e Anexo IV) e os índices oficiais. Não foram avaliados treinos/profissionais específicos; qualquer treino deve ser precedido de avaliação médica e respeitar limites individuais.

---

## 6. Lacunas da biblioteca e plano de atualização

| Lacuna | Impacto | Próximo passo |
|---|---|---|
| Link oficial da Lei 3.461/2019 não validado | Alto (4 questões de Legislação Especial) | Buscar no ALETO/SAPL e no DOE-TO; baixar PDF e registrar hash |
| Link direto do MRPR (edição vigente) não validado | Médio (Língua Portuguesa/redação oficial) | Localizar na página oficial da Presidência da República e verificar |
| Cursos gratuitos/videoaulas não verificados | Médio (didática para iniciantes) | Verificar canais oficiais/universidades e registrar URL + status |
| Acesso automatizado ao IBGE bloqueado (403) | Baixo/Médio (História/Geografia do TO) | Consulta manual ou API do IBGE; registrar dados oficiais usados |
| Plataformas de questões não auditadas quanto a preço/cobertura | Médio (plano de questões) | Testar acesso gratuito e registrar termos de uso |
| Legislação estadual administrativa do TO | Médio (Direito Administrativo) | Identificar no edital/DOE a lei exigida e verificar link oficial |
| Banco de questões do PCTO | Alto | Só existirá após a prova (25/04/2027) ou se a banca divulgar simulados; até lá, usar provas análogas oficiais |

**Política de atualização:** antes de cada ciclo semanal, revalidar os links críticos (leis estaduais, MRPR, editais) e registrar data/status em `materiais_verificados.csv`; links com falha saem do kit mínimo até serem corrigidos.

---

## 7. Fontes e arquivos

- `pesquisa/dados/materiais_verificados.csv` — resultado da verificação de URLs (status, título, data).
- `pesquisa/fontes-primarias/legislacao/` — HTML e texto das 29 normas federais.
- `pesquisa/dados/legislacao_federal_verificacao.json` — metadados, bytes, SHA-256, marcadores.
- `pesquisa/fontes-primarias/provas/` — PDFs oficiais de provas, gabaritos e padrões.
- `pesquisa/dados/bancas_manifest_downloads.json` — URLs, descrições e hashes dos arquivos Cebraspe.
- `pesquisa/scripts/legislacao_verificar_federal.py`, `materiais_verificar_urls.py`, `baixar_oficiais.py`, `questoes_extrair_pcma.py`.
- **Limitação:** a verificação foi feita por requisição HTTP em 28/12/2026; páginas com proteção anti-bot (IBGE, Qconcursos) retornaram 403 e não foram consideradas validadas. Não foram avaliados preços, qualidade de videoaulas ou licenciamento de conteúdo de plataformas.
