# Central Inteligente de Preparação PCTO — Oficial Investigador (PC/TO)

**App online (GitHub Pages):** https://maphebr.github.io/pcto-hoje/  
**Repositório:** https://github.com/MapheBR/pcto-hoje

Projeto em duas partes:

1. **Pesquisa concluída e auditada** — 10 documentos em `pesquisa/documentos/` (edital, mapa de conhecimento, banca/questões, materiais, metodologia, cronograma, arquitetura de agentes, especificação e auditoria) + **Documento 11** (relatório de verificação da apostila e atualização legislativa 2025/2026). Índice: `pesquisa/documentos/00-INDICE.md`. Dados em `pesquisa/dados/`; fontes em `pesquisa/fontes-primarias/`; scripts em `pesquisa/scripts/` e `app/scripts/`; registro de fontes em `pesquisa/registro-fontes.md`.
2. **Aplicativo PCTO Hoje** — PWA local-first em `app/`, evoluído após a pesquisa com apostila própria de 123 tópicos, 156 questões (132 oficiais + 24 autorais identificadas), correção assistida de redação, diagnóstico, reforço adaptativo e biblioteca de materiais verificados.

## Rodar o aplicativo

```powershell
cd "C:\Users\Suporte Tecnova\Desktop\PCTO"
python -m http.server 8765 --directory app
```

Abra **http://localhost:8765/index.html**. No Windows, dê dois cliques em `app\iniciar.bat`.

Mais detalhes: `app/README.md`.

## Equipe de agentes e skills (OpenCode)

- Agentes: `.opencode/agents/pcto-*.md` (10 especialistas).
- Skills: `.opencode/skills/pcto-*/SKILL.md` (12 procedimentos).
- Documento de arquitetura: `pesquisa/documentos/08-arquitetura-dos-agentes.md`.

## Situação atual (28/12/2026)

- Edital nº 1 – PCTO – Oficial Investigador (Cebraspe), publicado em 18/12/2026 (DOE-TO nº 7.206); 323 vagas; inscrições prováveis 11/01 a 01/02/2027; provas prováveis em 25/04/2027; sem retificações até a data.
- App funcional (desktop e mobile), **exclusivo para Oficial Investigador de Polícia Civil — PC/TO**: layout com **sidebar no computador** e coluna lateral na tela Hoje; **Apostila PCTO** própria com **123 tópicos** (um por tópico do item 19.2), pontos-chave e fonte oficial em cada seção; **Meu concurso** (guia completo do edital); **Cronograma completo** (17 semanas com foco, redação, TAF e dias); **Materiais** (58 recursos: 57 links verificados HTTP 200 + 1 de acesso manual — IBGE); **Resumos essenciais** das 12 disciplinas; resumos/anotações do aluno vinculados aos tópicos; **diagnóstico inicial (20 questões)** e **reforço adaptativo**; **156 questões** (132 oficiais: 81 A–E PC-MA 2026 Oficial Investigador + 27 A–E PC-CE 2025 Delegado + 19 A–D CBM-TO 2022 + 4 A–D CBM-TO 2021 + 1 A–E PC-MA 2026 Delegado — Marco Civil; + 24 autorais identificadas com comentário); simulado geral ou só disciplinas estudadas; revisão espaçada; **redação com correção assistida** (relatório heurístico, guia de rubrica 0–4, NPD, cópia para correção humana); TAF personalizado (flexões/abdominais todos os dias + 1 corrida por semana); evolução; avisos oficiais; mapa de conhecimento; backup e PWA offline (`pcto-hoje-v23`).
- Situação das fontes: 32/33 URLs da apostila respondem HTTP 200 (1 acesso manual: IBGE 403) e 30/30 fontes com trechos-âncora foram conferidas; 6/6 leis de 2025/2026 (EC 142/2026, Leis 15.245/2025, 15.358, 15.383, 15.384, 15.410 e 15.438/2026) verificadas no Planalto. A apostila foi atualizada com EC 142/2026 (Susp, fim da Polícia Ferroviária Federal, polícias penais/municipais), Lei 15.358/2026 (crime organizado), Lei 15.410/2026 (tortura doméstica), Leis 15.383/15.384/15.438/2026 (Maria da Penha/CPP) e a questão oficial `pcma26-77` recebeu nota de atualização. Limitações residuais: banco oficial curto em Estatística/Legislação Especial (coberto por autorais identificadas), correção de redação é heurística (não substitui examinador humano) e a prova oficial do PCTO só ocorre em 25/04/2027. Detalhes em `app/README.md` e `pesquisa/log-pesquisa.md`.
