---
name: Incidência de Assuntos PCTO
description: Procedimento para mapear a incidência de assuntos usando a taxonomia oficial do edital, cruzar pesos e gerar prioridades de estudo defensáveis.
---

# Incidência de Assuntos PCTO

Use após a catalogação de questões para transformar frequências em prioridades de estudo.

## Entradas
- Base de questões mapeadas (`pesquisa/dados/questoes_mapeadas.csv`).
- Taxonomia oficial: conteúdo programático (edital, pp. 60–63) e pesos por disciplina (p. 24).

## Passos
1. **Taxonomia**: crie IDs estáveis para tópicos (ex.: `INF-4.1` = Redes e Internet aplicadas à investigação → IPv4/IPv6...). Mantenha um dicionário `pesquisa/dados/taxonomia.csv`.
2. **Classificação**: cada questão recebe uma única disciplina e um tópico principal (até 2 subtópicos). Em dúvida, registre `revisar`.
3. **Matriz de incidência**: `questões por disciplina × ano/banca/prova`; `questões por tópico × disciplina`.
4. **Métricas**:
   - Frequência absoluta e relativa (IC 95% de Wilson).
   - Participação no total de questões da disciplina na amostra.
   - Comparação com peso oficial do edital (nº de questões na prova objetiva).
5. **Score de prioridade** (declarar a regra):
   - `Prioridade = 0,50 × peso_no_edital + 0,35 × incidência_histórica_normalizada + 0,15 × facilidade_de_ganho` (ou outra regra explicitada).
   - Classificar em P1 (alta), P2 (média), P3 (baixa).
6. **Checagem de robustez**: recalcule sem as provas de outros cargos/órgãos; se o ranking mudar, registre a sensibilidade.
7. **Leitura dos resultados**:
   - Disciplinas com maior peso no edital: Informática (17/80 = 21,25%), Língua Portuguesa e Matemática/RL (12,5% cada).
   - Verificar se a incidência histórica confirma ou não esse peso; explicar divergências.
8. **Entregar** ranking com justificativa, n e limitações; evitar rótulos absolutos ("sempre cai").

## Critérios de qualidade
- Nenhum tópico recebe prioridade sem regra e dados.
- Amostras pequenas são marcadas como indício.
- O peso oficial entra sempre como âncora, pois a prova futura seguirá o edital.

## Resultado esperado
- Matriz de incidência, ranking P1/P2/P3 por disciplina e tópico, e implicações para o cronograma.
