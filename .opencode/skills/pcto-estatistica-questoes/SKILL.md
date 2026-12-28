---
name: Análise Estatística de Questões PCTO
description: Procedimento reprodutível para medir incidência de disciplinas e tópicos em provas, calcular frequências, intervalos de confiança e índice de prioridade, com limitações explícitas.
---

# Análise Estatística de Questões PCTO

Use ao transformar questões catalogadas em indicadores de incidência e priorização.

## Entradas
- `pesquisa/dados/questoes_mapeadas.csv` (ou base equivalente).
- Peso oficial do edital (nº de questões por disciplina, p. 24 do edital oficial): Informática 17; Língua Portuguesa 10; Matemática e Raciocínio Lógico 10; Contabilidade Geral 5; Direitos Humanos 5; Estatística 5; Noções de Direito Administrativo 5; Noções de Direito Constitucional 5; Noções de Direito Penal 5; Noções de Direito Processual Penal 5; História e Geografia do Tocantins 4; Legislação Especial 4. Total = 80.

## Procedimento executável
1. **Validar a base**: n total, nº de provas, anos, cargos; eliminar duplicatas; conferir 10% das linhas contra o PDF.
2. **Definir denominador**:
   - Por disciplina: `freq = questões da disciplina / total de questões da base`.
   - Por tópico: `freq = questões do tópico / total de questões da disciplina` (mais interpretável em misturas de provas).
3. **Calcular estatísticas** (scripts em `pesquisa/scripts/`):
   - Contagem absoluta e percentual.
   - Intervalo de confiança de 95% (Wilson) para proporções.
   - Comparar com o peso do edital: `peso_edital = questões_disciplina / 80`.
   - Índice de prioridade (regra explícita): `IP = 0,50 × peso_edital + 0,35 × freq_histórica + 0,15 × custo_relativo`, onde custo_relativo é 1 para disciplinas de baixo custo (leis/português/RL) e menor para alto custo, se desejado — documentar a escala adotada.
4. **Amostra pequena**: se n < 30 ou n por disciplina < 5, não afirmar tendência; apresentar intervalo amplo e rotular "indício".
5. **Testes**: evite testes de hipótese com amostras pequenas; se usar, informe pressupostos e p-valor.
6. **Visualização**: tabelas Markdown; gráficos opcionais em `pesquisa/dados/` se ajudarem.
7. **Conferência**: recalcule manualmente 2 linhas e 1 percentual; valide arredondamentos (2 casas).

## Critérios de qualidade
- Todo número tem n, denominador e fonte da base.
- Script reproduzível e semente fixa, se houver.
- Nenhuma causalidade implícita ("cai mais porque...").

## Resultado esperado
- Tabelas de incidência por disciplina e tópico, IC95%, comparação com pesos, ranking de prioridade e seção de limitações.
