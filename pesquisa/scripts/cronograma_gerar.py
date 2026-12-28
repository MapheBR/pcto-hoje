# -*- coding: utf-8 -*-
"""Gera pesquisa/dados/cronograma.csv — 17 semanas (28/12/2026 a 25/04/2027)."""
import csv
from datetime import date, timedelta

start = date(2026, 12, 28)
weeks = [
    # fase, disciplinas_foco, meta_questoes, redacao, taf, revisao, marcos_oficiais, horas
    ('F1 Fundamentos', 'Diagnóstico; Informática (Windows/Office); Língua Portuguesa (interpretação); Matemática/RL (razões e proporções); TAF (adaptação)', 40, 0, '2x (adaptação)', 'Montar rotina, caderno de erros e flashcards', 'Preparar documentos de inscrição/isenção', 14),
    ('F1 Fundamentos', 'Informática (redes/Internet/segurança); Língua Portuguesa (coesão); Direito Penal (parte geral); TAF', 50, 1, '3x', 'Revisão D1/D3/D7; diagnóstico de redação', 'Inscrição abre em 11/01/2027 (provável)', 15),
    ('F1 Fundamentos', 'Inscrição; Informática (evidências digitais/OSINT); Matemática/RL (lógica); Direito Penal (crimes contra a pessoa); TAF', 60, 1, '3x', 'Revisão semanal; corrigir erros de lógica', 'Inscrição e pedido de isenção: 11/01 a 01/02/2027', 15),
    ('F1 Fundamentos', 'Informática (IA/criptoativos/legislação); Língua Portuguesa (morfossintaxe/reescrita); Contabilidade; TAF', 60, 1, '3x', 'Flashcards de Informática e Português', 'Pagamento da taxa e documentos de isenção em andamento', 15),
    ('F1 Fundamentos', 'Informática (revisão + questões); Direito Penal (patrimônio/dignidade sexual); Estatística (descritiva); TAF', 70, 1, '3x', 'Revisão cumulativa do mês; simulado curto de 20 Q', 'Inscrição encerra em 01/02/2027', 15),
    ('F2 Construção', 'Informática (Office 365); Língua Portuguesa (correspondência oficial); Processo Penal (inquérito); TAF', 70, 1, '3x', 'Revisão D7/D14; iniciar banco de erros por disciplina', 'Inscrição encerra 01/02; verificação da foto 02–03/02', 15),
    ('F2 Construção', 'Matemática/RL (equações/contagem); Direito Penal (leis especiais I); Contabilidade; TAF', 80, 1, '3x', 'Questões misturadas; revisão de penal', 'Acompanhar isenção (situação provisória em 15–17/02)', 15),
    ('F2 Construção', 'Processo Penal (prova/cautelares); Direito Constitucional (direitos e garantias); Informática; TAF', 80, 2, '3x', 'Revisão D14/D30; treino de redação com temas policiais', 'Isenção provisória 15–17/02; recursos 16–17/02', 15),
    ('F2 Construção', 'Estatística (probabilidade/amostragem); Direito Administrativo (atos/poderes); Língua Portuguesa; TAF', 80, 1, '3x', 'Simulado parcial de 30 Q; revisão de erros', 'Resultado da isenção 24/02; pagamento da taxa até 26/02', 15),
    ('F3 Intensificação', 'Informática (redes/segurança); Direito Penal (leis especiais II); Processo Penal; Direito Constitucional; TAF', 90, 2, '3x', 'Revisão de erros por causa; flashcards', 'Confirmar pagamento/inscrição', 15),
    ('F3 Intensificação', 'Contabilidade (BP/DRE); Estatística; Direito Administrativo; TAF', 90, 2, '3x', 'Simulado parcial de 40 Q; revisão de contabilidade', 'Relação provisória PcD 12/03; atendimento especializado 12–16/03', 15),
    ('F3 Intensificação', 'Direito Penal (crimes em espécie + leis); Língua Portuguesa; Matemática/RL; TAF', 100, 2, '3x', 'Revisão cumulativa; treino de redação cronometrado', 'Recursos PcD/atendimento 15–16/03', 15),
    ('F3 Intensificação', 'Informática (revisão intensiva); Processo Penal; Direitos Humanos; Legislação Especial; TAF', 100, 2, '3x', 'Simulado parcial de 40 Q; revisão de flashcards', 'Relações finais PcD/atendimento 31/03', 15),
    ('F4 Reta final', 'Simulado 1 (80 Q) + correção; Direito Penal; Direito Constitucional; TAF', 100, 2, '3x', 'Revisão dos erros do simulado; leis secas', 'Relações finais PcD/atendimento 31/03; locais de prova em 12/04', 15),
    ('F4 Reta final', 'Informática + Língua Portuguesa + Matemática/RL (revisão intensiva); Contabilidade/Estatística; TAF', 110, 2, '3x', 'Simulado 2 (40 Q) + revisão de erros', 'Edital de locais de prova 12/04', 15),
    ('F4 Reta final', 'Simulado 3 (80 Q) + redação; revisão geral; Direito Administrativo/Direitos Humanos/Legislação Especial/História-Geografia TO', 110, 2, '3x', 'Revisão dos pontos fracos; flashcards; revisão de leis', 'Locais de prova divulgados em 12/04', 15),
    ('F4 Reta final', 'Revisão leve: erros, leis, resumos e flashcards; 1 simulado curto; TAF leve', 100, 1, '2x (leve)', 'Revisão final; dormir bem; conferir documentos', 'PROVA OBJETIVA E DISCURSIVA: 25/04/2027 (provável)', 14),
]

rows = []
for i, (fase, foco, q, red, taf, rev, marcos, horas) in enumerate(weeks, 1):
    ini = start + timedelta(days=7 * (i - 1))
    fim = ini + timedelta(days=6)
    rows.append({
        'semana': i,
        'data_inicio': ini.strftime('%d/%m/%Y'),
        'data_fim': fim.strftime('%d/%m/%Y'),
        'fase': fase,
        'disciplinas_foco': foco,
        'meta_questoes': q,
        'redacao': red,
        'taf': taf,
        'revisao': rev,
        'marcos_oficiais': marcos,
        'horas_previstas': horas,
    })
    print(i, ini.strftime('%d/%m/%Y'), fim.strftime('%d/%m/%Y'), fase, horas)
with open('pesquisa/dados/cronograma.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print('Total horas:', sum(r['horas_previstas'] for r in rows), '| questões:', sum(r['meta_questoes'] for r in rows), '| redações:', sum(r['redacao'] for r in rows))
