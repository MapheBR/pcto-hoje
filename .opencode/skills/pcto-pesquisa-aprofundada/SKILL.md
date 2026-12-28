---
name: Pesquisa Aprofundada PCTO
description: Procedimento executável para investigar um tema do concurso PCTO (Oficial Investigador) com fontes reais, triangulação, registro de evidências e síntese com grau de confiança.
---

# Pesquisa Aprofundada PCTO

Use quando precisar investigar qualquer fato, tema, edital, banca, material ou dado do concurso PCTO 2026/2027 — cargo **Oficial Investigador de Polícia Civil**.

## Entradas
- Pergunta de pesquisa delimitada (uma frase).
- Escopo: cargo, etapa, disciplina ou fonte.
- Data de referência (padrão: 28/12/2026, horário de Brasília).

## Procedimento executável
1. **Delimitar**: escreva a pergunta, o que seria uma resposta satisfatória e o que está fora do escopo. Nunca pesquise "tudo sobre o concurso" de uma vez.
2. **Planejar consultas** (3 a 6 consultas iniciais):
   - Use `websearch` com termos exatos entre aspas: `"PC TO 26 OFICIAL"`, `"Oficial Investigador" "Cebraspe"`, `site:cebraspe.org.br`, `site:to.gov.br`, `site:planalto.gov.br`, `site:al.to.gov.br`.
   - Para páginas dinâmicas, tente `webfetch`; se falhar (erro de TLS/transporte), use Python `requests` via shell com `User-Agent: Mozilla/5.0` e grave o HTML em `pesquisa/fontes-primarias/`.
   - Se a página for SPA (React), procure a API no JavaScript (`main.*.js`) e consulte os endpoints JSON.
3. **Coletar evidência bruta**:
   - Grave PDFs/HTMLs em `pesquisa/fontes-primarias/` com nome descritivo.
   - Extraia texto com PyMuPDF (`import pymupdf`) ou `pypdf`; verifique se há caracteres de substituição (`�`). Prefira PDF oficial do Cebraspe.
   - Para cada trecho relevante, anote: arquivo, página, item, texto literal curto.
4. **Classificar cada fonte** (ver skill `pcto-verificacao-fontes`):
   - Nível 1: oficial/normativa (edital, Diário Oficial, lei, site gov).
   - Nível 2: banca (Cebraspe: editais, provas, gabaritos, comunicados).
   - Nível 3: instituições reconhecidas (IBGE, CFP, ANPD, universidades, imprensa pública).
   - Nível 4: plataformas de questões/cursos e imprensa especializada.
   - Nível 5: relatos, redes sociais, vídeos.
5. **Triangular**: toda afirmação factual relevante precisa de:
   - fonte primária; ou
   - duas fontes secundárias independentes e confiáveis, com a ressalva "provável".
6. **Registrar** em `pesquisa/registro-fontes.md` (tabela) e, se for pesquisa de um especialista, no arquivo `pesquisa/parciais/NN-tema.md`.
   - Datas: publicação (se houver) e consulta (DD/MM/AAAA).
   - Status: `confirmada` / `provável` / `não confirmada` / `refutada`.
7. **Sintetizar** no formato:
   - Resposta curta (3–5 linhas).
   - Evidências (tabela afirmação → fonte → local → status).
   - O que não foi possível confirmar e por quê.
   - Implicações práticas para o candidato.
   - Próximos passos de verificação.
8. **Parar** quando: a pergunta estiver respondida por fonte primária; ou após 3 tentativas razoáveis sem fonte, registrando a lacuna. Não preencher lacuna com suposição.

## Critérios de qualidade
- Zero afirmação factual sem fonte rastreável.
- Links clicáveis completos e data de consulta.
- Separação explícita entre fato, inferência e recomendação.
- Nenhuma mistura entre cargos (Oficial Investigador, Delegado, Perito).

## Resultado esperado
- Seção ou arquivo de pesquisa com evidências verificáveis, limitações declaradas e síntese acionável.
- Registro em `pesquisa/registro-fontes.md`.
