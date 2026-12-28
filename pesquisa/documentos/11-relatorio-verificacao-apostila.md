# 11 — Relatório de verificação da apostila e atualização legislativa (28/12/2026)

## Objeto

Verificar a procedência do conteúdo da **Apostila PCTO** (`app/data/apostila.json`, 12 capítulos, 123 tópicos — um por tópico do item 19.2 do edital) e das atualizações legislativas de 2025/2026 que afetam o edital do cargo de **Oficial Investigador de Polícia Civil — PC/TO** (Cebraspe, Edital nº 1, 2026/2027).

## Método

1. **Fonte de cada tópico:** cada uma das 123 seções indica uma fonte oficial (edital, Constituição, código, lei, PDF do ALETO, MRPR, CFC ou portal do Tocantins).
2. **Checagem de URL e de conteúdo:** `app/scripts/verificar_apostila.py` baixou as 33 URLs distintas citadas, confirmou HTTP 200 e procurou trechos-âncora (artigos, prazos, expressões) no texto oficial. PDFs foram lidos com PyMuPDF; páginas HTML tiveram entidades resolvidas (`html.unescape`) e tags removidas.
3. **Leis recentes:** o mesmo script verificou seis normas de 2025/2026 citadas na apostila, baixadas do Planalto.
4. **Auditoria de alterações:** `app/scripts/auditar_2026.py` baixou os textos consolidados do Planalto para `pesquisa/fontes-primarias/legislacao/atual_*.txt` e destacou alterações de 2025/2026. As seções afetadas foram revisadas manualmente.

## Resultado da verificação automática

Saída registrada em `pesquisa/dados/verificacao_apostila.json`:

- **33 URLs distintas** de fonte: **32 HTTP 200** + **1 acesso manual** (IBGE, HTTP 403 para requisições automatizadas).
- **30 fontes com trechos-âncora OK**, **0 com falha**.
- **2 páginas institucionais genéricas** sem trecho-âncora (Governo do Tocantins e Naturatins — usadas como porta de entrada oficial).
- **6/6 leis de 2025/2026 OK**:
  - Lei nº 15.358/2026 — Marco Legal do Combate ao Crime Organizado;
  - Lei nº 15.410/2026 — altera a Lei de Tortura;
  - Lei nº 15.245/2025 — altera a Lei nº 12.850/2013;
  - Lei nº 15.383/2026 — monitoração eletrônica na Lei Maria da Penha;
  - Lei nº 15.384/2026 — violência vicária na Lei Maria da Penha;
  - Lei nº 15.438/2026 — altera o CPP e a Lei Maria da Penha.
- A EC nº 142/2026 foi verificada dentro do texto consolidado da Constituição (art. 144 e art. 144-A).

## Achados corrigidos nesta rodada

1. **Tortura:** a Lei nº 9.455/1997 não consta do rol constitucional de crimes imprescritíveis; ela é inafiançável e insuscetível de graça ou anistia (CF, art. 5º, XLIII; Lei 9.455, art. 1º, § 6º). A apostila dizia “imprescritível” e foi corrigida. A Lei nº 15.410/2026 incluiu a tortura contra a mulher no contexto de violência doméstica (art. 1º, III).
2. **Segurança pública (EC nº 142/2026):** o art. 144 foi alterado; a Polícia Ferroviária Federal foi revogada; foram incluídas as polícias penais (EC 104/2019 já previa) e as polícias municipais (EC 142/2026), além do Susp no art. 144-A. A apostila e o resumo essencial de Constitucional foram atualizados.
3. **Maria da Penha (Leis 15.383, 15.384 e 15.438/2026):** inclusão da violência vicária (art. 7º, VI), do vicaricídio (art. 121-B do CP, hediondo — Lei 8.072, art. 1º, I-C), da monitoração eletrônica (arts. 12-D e 22, VIII) e da decadência de 12 meses para queixa/representação (art. 16-A; CPP, art. 38, § 2º).
4. **Crime organizado (Leis 15.245/2025, 15.358/2026 e 15.487/2026):** atualização dos arts. 2º, 21-A da Lei 12.850/2013; criação dos crimes de domínio social estruturado e favorecimento e da figura da organização criminosa ultraviolenta; inclusão no rol de hediondos; art. 40-A da Lei de Drogas (penas em dobro).
5. **Resumo essencial de Penal:** corrigido “lugar do crime = teoria da atividade” para **teoria da ubiquidade** (art. 6º do CP), mantendo o tempo do crime como teoria da atividade (art. 4º).
6. **Questão oficial `pcma26-77`:** aplicada antes da EC 142/2026; recebeu `nota_atualizacao` exibida no feedback do quiz para alertar que o gabarito oficial E reflete o texto anterior e que a Polícia Ferroviária Federal foi revogada.
7. **Lei Estadual 4.653/2025:** o resumo essencial dizia “cria/unifica o cargo”; foi corrigido para “extingue agente e escrivão de polícia e aproveita seus ocupantes como Oficial Investigador, mantidas classes e referências” (art. 2º).

## Limites que permanecem

- **IBGE:** acesso automatizado bloqueado (HTTP 403); o link permanece como acesso manual.
- **Banco oficial:** 132 questões oficiais do Cebraspe (81 PC-MA Oficial Investigador + 27 PC-CE Delegado + 19 CBM-TO 2022 + 4 CBM-TO 2021 + 1 PC-MA Delegado — Marco Civil). Estatística (4) e Legislação Especial (2) ainda têm pouco item oficial; há 24 questões autorais identificadas com comentário, que **não** são oficiais.
- **Apostila:** é material de apoio próprio, não substitui a lei seca, o edital nem os materiais oficiais. Legislação e jurisprudência podem mudar após 28/12/2026.
- **Redação:** a correção assistida é heurística (métricas textuais) e não substitui examinador humano; o botão “Copiar texto + relatório” permite levar o texto a um professor/colega.
- **Prova oficial do PCTO:** só ocorre em 25/04/2027 (provável); não há gabarito oficial do certame antes disso.

## Reprodutibilidade

```powershell
python -X utf8 app/scripts/build_apostila.py
python -X utf8 app/scripts/verificar_apostila.py
python -X utf8 app/scripts/auditar_2026.py cf l9455 l11343 l11340 l12850 l15358
```
