---
name: Auditoria e Validação PCTO
description: Protocolo independente para auditar a pesquisa e os 10 documentos do PCTO, com amostragem contra fontes primárias, classificação de achados e veredito formal.
---

# Auditoria e Validação PCTO

Use antes de entregar qualquer documento ou rodada final da pesquisa.

## Entradas
- Documentos finais em `pesquisa/documentos/` (ou caminho indicado).
- Fontes primárias em `pesquisa/fontes-primarias/`.
- Registro de fontes `pesquisa/registro-fontes.md` e parciais em `pesquisa/parciais/`.

## Procedimento executável
1. **Congelar escopo**: liste arquivos e versões auditadas (data/hora).
2. **Checklist de completude** (por documento): o documento responde ao que promete? Tem fontes? Separa confirmado/provável/não confirmado? Separa cargos? Declara limitações?
3. **Amostragem factual**: selecione ≥ 20 pontos críticos e confira no PDF oficial (itens/páginas):
   - vagas totais e por reserva; remuneração; requisitos (graduação + CNH B);
   - taxa; período de inscrição; data das provas;
   - nº de questões e pesos por disciplina; nota de corte (40 pontos) e cortes classificatórios;
   - regras da discursiva (15 linhas, 20 pontos, NPD = NC − 4×NE/TL, mínimo 10);
   - TAF (4 testes e índices por sexo); avaliação psicológica; investigação social; curso de formação (450 h, média 70, nota 50);
   - cronograma (Anexo I); conteúdo programático.
4. **Checagem de consistência cruzada**: extraia números/datas de todos os documentos e compare (ex.: 323 vagas, R$ 7.917,97, 80 questões, 25/04/2027, 17 semanas). Aponte divergências.
5. **Checagem estatística**: recalcule 3 indicadores; verifique n, denominador, IC e arredondamento; aponte inferências indevidas.
6. **Checagem de fontes**: abra uma amostra de links; verifique se a fonte diz o que o documento afirma (especialmente nível 4/5 rotulados como prováveis).
7. **Riscos**: promessas de resultado, orientação médica/psicológica inadequada, plágio, dados sensíveis, links quebrados.
8. **Classificar achados**:
   - **Crítico**: fato errado que pode prejudicar o candidato (data, valor, requisito, regra) ou informação inventada.
   - **Alto**: inconsistência relevante entre documentos ou conclusão sem suporte.
   - **Médio**: lacuna de rastreabilidade, fonte fraca rotulada como forte, limitação não declarada.
   - **Baixo**: formatação, estilo, clareza.
9. **Veredito**: `APROVADO` (nenhum crítico/alto); `APROVADO COM RESSALVAS` (somente médios/baixos); `REPROVADO` (qualquer crítico/alto não corrigido). Se reprovado, indicar correções e exigir reauditoria.

## Critérios de qualidade
- Auditor não aceita "achismo" nem fonte única fraca para fato crítico.
- Cada achado tem arquivo, seção/linha, evidência e correção sugerida.
- Auditoria registra o que conferiu, não apenas o que falhou.

## Resultado esperado
- Relatório `09-auditoria.md` (ou documento de auditoria final) com matriz de achados, amostra conferida, veredito e assinatura da rodada.
