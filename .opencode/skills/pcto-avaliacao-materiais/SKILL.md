---
name: Pesquisa e Avaliação de Materiais PCTO
description: Rubrica executável para localizar, verificar e avaliar materiais de estudo do PCTO, selecionando um kit mínimo confiável e sinalizando links não verificados.
---

# Pesquisa e Avaliação de Materiais PCTO

Use ao buscar, comparar e recomendar materiais (leis, apostilas, videoaulas, questões, livros, ferramentas).

## Procedimento executável
1. **Mapear a necessidade**: disciplina, tópico do edital, nível do candidato (iniciante) e tempo disponível (~2h30/dia).
2. **Priorizar fontes gratuitas e oficiais**: planalto, ALETO, Cebraspe, IBGE, CFP, ANPD, gov.br, canais oficiais, bibliotecas digitais.
3. **Verificar cada link**: acesse com `webfetch` ou Python `requests`; registre status (200/erro), título real da página, data de consulta. Não recomende link que não abriu.
4. **Avaliar com rubrica 1–5** (0 = não atende; 5 = excelente):
   - Aderência ao edital (cobre tópicos e formato);
   - Atualidade (atualizado para 2026/2027);
   - Autoridade da fonte;
   - Acessibilidade (gratuito ou custo declarado);
   - Qualidade didática (clareza, exemplos, progressão);
   - Cobertura (extensão);
   - Risco de desatualização.
5. **Classificar**:
   - `Aprovado` (média ≥ 4 e nenhum critério < 3);
   - `Aprovado com ressalva` (média ≥ 3,5);
   - `Não recomendado` (média < 3,5 ou aderência < 3).
6. **Montar o kit mínimo** por disciplina: 1 fonte normativa/teoria + 1 banco de questões + 1 ferramenta de revisão. Evitar excesso de materiais.
7. **Transparência**: se o material é pago, informar; não inventar preços; não usar link de afiliado; não prometer resultado.
8. **Registrar** tabela: `material | tipo | disciplina/tópicos | URL | gratuito/pago | nota por critério | média | classificação | data de verificação | observações`.

## Critérios de qualidade
- Todo material recomendado foi aberto e verificado em 28/12/2026.
- Lacunas de materiais (ex.: tópico sem fonte gratuita adequada) são declaradas.
- Nenhuma reprodução integral de conteúdo protegido.

## Resultado esperado
- `05-materiais.md` com biblioteca avaliada, kit mínimo inicial, links com falha e plano de atualização.
