---
name: Análise de Editais PCTO
description: Checklist executável para ler e extrair integralmente um edital do concurso PCTO (abertura, anexos, retificações), com referência de item e página e detecção de lacunas.
---

# Análise de Editais PCTO

Use ao analisar o edital de abertura, retificações, editais de resultados ou qualquer norma do certame.

## Arquivos de referência
- PDF oficial Cebraspe (68 pp.): `pesquisa/fontes-primarias/edital-oficial-investigador-cebraspe.pdf`
- Texto extraído: `pesquisa/fontes-primarias/edital-oficial-investigador-oficial.txt`
- Páginas: `pesquisa/fontes-primarias/edital-oficial-paginas/pNN.txt` (NN = 01 a 68)
- Portal/API: `https://www.cebraspe.org.br/concursos/pc_to_26_oficial` e `https://apis.cebraspe.org.br/cebraspe/eventos/pc_to_26_oficial`

## Procedimento executável
1. **Integridade**: registre hash, nº de páginas, data e origem do PDF. Compare com espelhos; se divergirem, prevalece o Cebraspe.
2. **Sumário**: localize no texto todos os itens de primeiro nível (`^\d+ [A-Z...]`) e anexos; monte o mapa de seções com páginas.
3. **Extração por bloco** (preencha a tabela do resultado):
   - Identificação: órgãos, comissão, banca, número e data do edital.
   - Cargo: requisitos, descrição sumária, remuneração, jornada.
   - Vagas: quadro total e reservas; regras de reserva (PcD, negro, indígena, quilombola); procedimentos de heteroidentificação/verificação.
   - Inscrição: período, taxa, isenção (leis e prazos), foto, atendimento especializado, local de provas.
   - Etapas: ordem, caráter, responsável, local.
   - Prova objetiva: formato, nº de questões por disciplina, pontuação, nota mínima, corte classificatório, critérios de desempate.
   - Prova discursiva: tipo, limite de linhas, pontuação, fórmula, critérios de correção, nota mínima.
   - Exames médicos; TAF (índices por sexo, tentativas, remarcações); avaliação psicológica; investigação social (documentos); curso de formação (carga horária, aprovação).
   - Nota final, desempate, recursos, disposições finais.
   - Cronograma (Anexo I) e conteúdo programático (item 19).
4. **Datar tudo**: transcreva cada regra com `(item X, p. N)` e, quando útil, texto literal curto entre aspas.
5. **Verificar retificações**: consulte a API (`arquivosEdital`), o Diário Oficial do TO e busca web por "retificação PC TO 26 OFICIAL". Se não houver, escreva "nenhuma retificação localizada até 28/12/2026".
6. **Pegadinhas**: procure palavras-chave `não`, `somente`, `exclusivamente`, `eliminatório`, `nota mínima`, `mínimo`, `até`, `prazo`, `obrigatório`, `facultativo` e liste as restrições críticas.
7. **Lacunas**: liste o que o edital não define (datas posteriores, bibliografia, critérios de heteroidentificação, etc.) e onde será definido (edital específico).

## Critérios de qualidade
- Nenhuma regra sem referência de item/página.
- Distinguir "data provável" (Anexo I) de data garantida.
- Nunca completar o edital com presunção; use "não previsto/não definido".

## Resultado esperado
- Documento `01-analise-edital.md` ou seção equivalente com tabelas, trechos-chave, pegadinhas, lacunas e referências.
- Lista de retificações (ou ausência confirmada) com data de consulta.
