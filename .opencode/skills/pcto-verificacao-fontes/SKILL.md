---
name: Verificação de Fontes Oficiais PCTO
description: Protocolo para classificar, verificar, registrar e resolver conflitos entre fontes do concurso PCTO, com rótulos de confiança e esquema de registro padronizado.
---

# Verificação de Fontes Oficiais PCTO

Use sempre que uma informação for incorporada aos documentos do PCTO ou quando houver conflito entre fontes.

## Hierarquia (prevalece o nível menor)
| Nível | Tipo | Exemplos | Rótulo máximo |
|---|---|---|---|
| 1 | Oficial/normativa | Edital, Diário Oficial do TO, leis, Constituição, atos SECAD/SSP/PC-TO | confirmada |
| 2 | Banca | Cebraspe: edital, retificações, provas, gabaritos, comunicados | confirmada (para o que a banca afirma) |
| 3 | Institucional reconhecida | IBGE, CFP, ANPD, Planalto, ALETO, universidades, imprensa pública | provável / confirmada se norma |
| 4 | Especializada/plataforma | Qconcursos, Gran, Estratégia, Tec, notícias de concursos | provável |
| 5 | Relato/redes | vídeos, posts, fóruns, comentários | não confirmada |

## Procedimento de verificação (executável)
1. **Abrir a fonte original**: não confie em trecho de busca; abra a URL com `webfetch` ou Python `requests` e grave o arquivo em `pesquisa/fontes-primarias/` quando for documento.
2. **Extrair identificadores**: título, órgão emissor, número do edital/lei, data de publicação, data de atualização, URL canônica.
3. **Conferir conteúdo**: localize o trecho exato (item/página/artigo). Para PDF, cite página e item; para lei, artigo e parágrafo.
4. **Checar vigência**: a norma ainda está em vigor na data do edital? Houve alteração? (Use Planalto/ALETO/Diário Oficial.)
5. **Checar consistência**: a informação aparece em mais de uma fonte independente? Há contradição com o edital?
6. **Classificar status**:
   - `confirmada`: consta em fonte nível 1/2 ou norma oficial aberta.
   - `provável`: fonte nível 3/4 competente, sem confirmação primária.
   - `não confirmada`: apenas relato/indício, ou versões conflitantes sem prevalência.
   - `refutada`: contradita por fonte de maior nível.
7. **Registrar** na tabela de `pesquisa/registro-fontes.md`:
   `ID | Data da consulta | Fonte (nome) | Tipo/Nível | URL | Publicação/Atualização | Conteúdo extraído | Local (item/página) | Status | Usado em`.
8. **Conflito**: prevalece o nível mais alto; registre o conflito em `pesquisa/contradicoes.md` com as duas versões, a decisão e a justificativa. Nunca descarte silenciosamente a versão divergente.
9. **Links quebrados**: registrar "falha de verificação em DD/MM/AAAA (erro)" e não usar como fonte confirmada. Tentar espelho oficial ou cache antes.

## Critérios de aceite
- Toda linha de fato relevante nos documentos tem `[Fonte: ...]` ou remissão ao registro.
- Nenhum dado de nível 4/5 é rotulado como "confirmado".
- Números financeiros, datas, prazos e requisitos só entram como confirmados com fonte oficial.

## Resultado esperado
- Registro atualizado, status consistente, conflitos documentados e lista de lacunas de verificação.
