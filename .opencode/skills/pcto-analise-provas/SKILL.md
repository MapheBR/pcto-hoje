---
name: Análise de Provas Anteriores PCTO
description: Procedimento para localizar, baixar, catalogar e mapear provas e gabaritos oficiais relevantes ao concurso PCTO, com classificação de questões por disciplina e tópico do edital.
---

# Análise de Provas Anteriores PCTO

Use ao localizar, validar ou analisar provas, gabaritos e questões de concursos anteriores da PC-TO e de certames análogos do Cebraspe.

## Procedimento executável
1. **Localizar**:
   - `websearch`: `site:cebraspe.org.br "PC TO" prova`, `site:cebraspe.org.br PC-TO 2014`, `"Polícia Civil do Tocantins" 2014 prova oficial`, `"PCTO" "Oficial Investigador" prova`.
   - Verifique o último concurso da PC-TO mencionado em fonte oficial (a notícia do Governo do TO cita 2014) e confirme banca e cargos.
   - Priorize PDFs oficiais da banca (`cdn.cebraspe.org.br`) ou do Diário Oficial.
2. **Baixar** para `pesquisa/fontes-primarias/provas/` com padrão `pcto-AAAA-cargo-prova.pdf` / `...-gabarito.pdf`. Use Python `requests` com streaming e verifique tamanho/assinatura `%PDF`.
3. **Catalogar** em tabela: prova_id, ano, banca, cargo, órgão, tipo (prova/gabarito), nº de questões, formato (certo-errado / múltipla escolha), disciplinas, URL, arquivo local, status de verificação.
4. **Extrair questões**:
   - Use PyMuPDF para texto; se for imagem, registre a limitação (não invente OCR).
   - Transcreva enunciado e alternativas quando necessário; confira o gabarito oficial.
   - Atribua `id` (ex.: `PCTO2014-OI-Q001`).
5. **Mapear ao edital atual**:
   - Disciplinas oficiais: Contabilidade Geral; Direitos Humanos; Estatística; História e Geografia do Tocantins; Informática; Legislação Especial; Língua Portuguesa; Matemática e Raciocínio Lógico; Noções de Direito Administrativo; Noções de Direito Constitucional; Noções de Direito Penal; Noções de Direito Processual Penal.
   - Tópicos conforme item 19.2 do edital (pp. 60–63).
   - Salve em `pesquisa/dados/questoes_mapeadas.csv` com colunas: `id_prova,ano,banca,cargo,disciplina,topico_edital,subtopico,id_questao,gabarito,formato,fonte_url,observacoes`.
6. **Distingues fontes**: prova oficial da PC-TO ≠ prova de outro cargo/órgão ≠ questão de plataforma. Nunca misture no mesmo total sem indicar origem.
7. **Análise**: conte frequência por disciplina/tópico, tipos de comando (interpretação, aplicação, memorização, "exceto"), e registre n e limitações. Amostra pequena não permite tendência robusta.

## Critérios de qualidade
- Toda questão do CSV tem prova e URL de origem.
- Gabarito oficial preferível; se indisponível, registre "sem gabarito oficial".
- Nenhuma questão inventada ou "adaptada" sem rótulo.

## Resultado esperado
- Catálogo de provas em `03-provas-anteriores.md`, PDFs em `pesquisa/fontes-primarias/provas/` e CSV de questões quando houver dados suficientes.
