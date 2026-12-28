# Índice — Documentos da Fase de Pesquisa PCTO

**Concurso:** Polícia Civil do Tocantins — Oficial Investigador de Polícia Civil (Edital nº 1, Cebraspe, 2026/2027)
**Data de referência:** 28/12/2026
**Veredito da auditoria:** APROVADO COM RESSALVAS (ver Documento 10)
**Aplicativo:** desenvolvido e em evolução (`app/`, PWA local-first PCTO Hoje — ver `app/README.md`). Este índice registra a fase de pesquisa; o relatório de verificação da apostila está no Documento 11 e o histórico de rodadas em `pesquisa/log-pesquisa.md`.

| # | Documento | Arquivo | Conteúdo principal |
|---:|---|---|---|
| 1 | Situação do Concurso | `01-situacao-do-concurso.md` | Identificação, cronologia, vagas, situação em 28/12/2026, próximos marcos |
| 2 | Análise do Edital | `02-analise-do-edital.md` | Regras completas, provas, TAF, discursiva, etapas, pegadinhas, lacunas, retificações |
| 3 | Mapa de Conhecimento | `03-mapa-de-conhecimento.md` | Disciplina → assunto → subassunto, prioridades, profundidade, fontes e questões |
| 4 | Análise de Bancas e Questões | `04-analise-bancas-e-questoes.md` | Cebraspe, formatos A–E × C/E, catálogo de provas, incidência PC-MA 2026 (n=81) |
| 5 | Biblioteca de Materiais | `05-biblioteca-de-materiais.md` | Fontes normativas e provas verificadas, portais, links com falha, kit mínimo |
| 6 | Metodologia de Preparação | `06-metodologia-de-preparacao.md` | Princípios, rotina 2h30, questões, revisão espaçada, redação, TAF, indicadores |
| 7 | Cronograma Estratégico | `07-cronograma-estrategico.md` | 17 semanas (253 h; 1.390 questões; 24 redações), fases, marcos, adaptação |
| 8 | Arquitetura dos Agentes | `08-arquitetura-dos-agentes.md` | 10 agentes, 12 skills, permissões, fluxo, política de evidências, nota de execução |
| 9 | Especificação do Sistema | `09-especificacao-do-sistema.md` | Telas, requisitos, motor adaptativo, dados, automação, decisões pendentes |
| 10 | Auditoria Final | `10-auditoria-final.md` | 26/26 checagens, achados, lacunas, fontes a monitorar, decisões do usuário |
| 11 | Verificação da Apostila | `11-relatorio-verificacao-apostila.md` | Procedência dos 123 tópicos, 32/33 URLs 200 + IBGE manual, 6/6 leis 2025/2026, achados e limites |

## Dados e scripts principais
- `pesquisa/dados/cronograma.csv` — 17 semanas.
- `pesquisa/dados/questoes_mapeadas.csv` — 100 questões PC-MA 2026 + gabaritos + classificação.
- `pesquisa/dados/incidencia_por_disciplina.csv` e `incidencia_por_assunto.csv` — frequências, IC95% e IP.
- `pesquisa/dados/materiais_verificados.csv` — verificação de URLs.
- `pesquisa/dados/legislacao_federal_verificacao.json` — 29 normas do Planalto.
- `pesquisa/scripts/` — scripts reprodutíveis (extração, incidência, cronograma, auditoria, verificação de links).
- `pesquisa/registro-fontes.md` — fichas F01–F17; `pesquisa/log-pesquisa.md` — registro cronológico.

## Ressalvas principais
1. Incidência baseada em uma única prova análoga (PC-MA 2026, n=81 em escopo) — preliminar.
2. Links oficiais: Lei Estadual 3.461/2019, MRPR e demais fontes da apostila foram verificados em 28/12/2026 (Documento 11); o IBGE permanece como acesso manual (HTTP 403 automatizado) e videoaulas gratuitas extras ainda podem ser incorporadas.
3. Subagentes especialistas interrompidos por limite de uso gratuito; consolidação na sessão principal, sem auditor independente.
4. Concurso PC-TO 2014 (banca/provas) não confirmado em fontes oficiais.
5. Datas do Anexo I são prováveis; fases seguintes dependem de editais específicos.
