// Motor pedagógico: plano do dia, questões, revisão espaçada, estatísticas e regras adaptativas.
import { addDays, diffDays, formatDateLong, formatMinutes, isoToDate, todayISO } from './store.js';

export async function loadData() {
  const [plano, trilha, questoes, temas, avisos, materiais, resumos, concurso, apostila] = await Promise.all([
    fetch('./data/plano.json').then(r => r.json()),
    fetch('./data/trilha.json').then(r => r.json()),
    fetch('./data/questoes.json').then(r => r.json()),
    fetch('./data/redacao_temas.json').then(r => r.json()),
    fetch('./data/avisos.json').then(r => r.json()),
    fetch('./data/materiais.json').then(r => r.json()),
    fetch('./data/resumos.json').then(r => r.json()),
    fetch('./data/concurso.json').then(r => r.json()),
    fetch('./data/apostila.json').then(r => r.json()),
  ]);
  return {
    plano, trilha, questoes, temas, avisos, materiais, resumos, concurso, apostila,
    qById: new Map(questoes.questoes.map(q => [q.id, q])),
    disc: trilha.disciplinas,
    pesos: Object.fromEntries(Object.entries(trilha.disciplinas).map(([k, v]) => [k, v.peso])),
  };
}

export function getWeek(data, date) {
  return data.plano.semanas.find(s => date >= s.inicio && date <= s.fim) || null;
}

export function getAllActivities(data) {
  const out = [];
  for (const s of data.plano.semanas) {
    for (const [date, d] of Object.entries(s.dias)) {
      for (const a of d.atividades) out.push({ ...a, dia: date, semana: s.semana, fase: s.fase });
    }
  }
  return out;
}

export function getActivityById(data, id) {
  return getAllActivities(data).find(a => a.id === id) || null;
}

export function actStatus(state, id) {
  return state.atividades[id]?.status || 'pendente';
}

export function priorityOf(data, disciplina) {
  return data.disc[disciplina]?.prioridade || 'P3';
}

function dayOfWeek(iso) { return isoToDate(iso).getDay(); }

export function buildTodayPlan(state, data, date = todayISO()) {
  const perfil = state.perfil;
  const result = {
    date, week: null, isSunday: false, beforeStart: false, afterExam: false,
    activities: [], minutesTotal: 0, minutesDone: 0, overdueCount: 0, pulledCount: 0, droppedIds: [],
    motivos: [], nextPreview: null, dueReviews: 0, adaptiveAlerts: [],
  };
  if (date < perfil.dataInicio) { result.beforeStart = true; return result; }
  if (date > perfil.dataProva) { result.afterExam = true; return result; }
  result.dueReviews = getDueReviews(state, date).length;
  result.adaptiveAlerts = getAdaptiveAlerts(state, data, date);

  const week = getWeek(data, date);
  result.week = week;
  const isSunday = dayOfWeek(date) === perfil.diaLeve;
  result.isSunday = isSunday;
  if (week) {
    result.motivos.push(`Semana ${week.semana} · ${week.fase}`);
    result.motivos.push(`Foco da semana: ${week.foco.split(';').slice(0, 2).join(';')}`);
    if (week.marcos?.length) result.motivos.push(`Marco oficial: ${week.marcos[0]}`);
  }
  if (isSunday) {
    result.motivos.push('Domingo é dia leve: revisão opcional e descanso.');
    result.nextPreview = previewNextDay(state, data, date);
    return result;
  }
  if (!week || !week.dias[date]) {
    result.nextPreview = previewNextDay(state, data, date);
    return result;
  }
  const day = week.dias[date];
  const budget = perfil.tempoDiarioMin || day.minutos;
  const base = day.atividades.map(a => ({ ...a, dia: a.dia || date, origem: 'plano', dataOriginal: date, status: actStatus(state, a.id) }));

  // Atividades atrasadas dos últimos 6 dias (teoria/questões/revisão_leve, <=50 min)
  const todayActs = base;
  const startLookback = addDays(date, -6);
  const candidates = [];
  for (const s of data.plano.semanas) {
    for (const [d, dinfo] of Object.entries(s.dias)) {
      if (d >= date || d < startLookback || d < perfil.dataInicio) continue;
      for (const a of dinfo.atividades) {
        if (actStatus(state, a.id) !== 'pendente') continue;
        if (!['teoria', 'questoes', 'revisao_leve'].includes(a.tipo)) continue;
        if ((a.minutos || 0) > 50) continue;
        candidates.push({ ...a, dia: d, origem: 'reprogramada', dataOriginal: d, status: 'pendente' });
      }
    }
  }
  candidates.sort((a, b) => (a.dia < b.dia ? -1 : a.dia > b.dia ? 1 : 0));
  result.overdueCount = candidates.length;
  let current = [...todayActs];
  let currentTotal = current.reduce((s, a) => s + (a.status === 'concluida' ? 0 : a.minutos), 0);
  const pulled = [];
  const fixedTypes = new Set(['taf', 'redacao', 'simulado']);
  for (const cand of candidates) {
    if (pulled.length >= 2) break;
    if (pulled.some(p => p.id === cand.id)) continue;
    if (currentTotal + cand.minutos <= budget) {
      pulled.push(cand); currentTotal += cand.minutos; continue;
    }
    // tentar abrir espaço removendo a última atividade não fixa de hoje
    for (let i = current.length - 1; i >= 0; i--) {
      const a = current[i];
      if (a.status !== 'pendente' || fixedTypes.has(a.tipo) || a.origem === 'reprogramada') continue;
      if (!['teoria', 'questoes', 'revisao_leve'].includes(a.tipo)) continue;
      if (a.minutos >= cand.minutos && current.length > 1) {
        current.splice(i, 1);
        result.droppedIds.push(a.id);
        currentTotal += cand.minutos - a.minutos;
        pulled.push(cand);
        break;
      }
    }
  }
  if (pulled.length) {
    result.pulledCount = pulled.length;
    result.motivos.push(`${pulled.length} atividade(s) atrasada(s) reprogramada(s) para hoje.`);
    current = [...pulled, ...current];
  }
  // Reforço adaptativo: se há alerta de baixo acerto em uma disciplina, troca uma atividade de teoria
  // (que não seja a atividade atual) por questões de reforço dessa disciplina.
  if (result.adaptiveAlerts.length) {
    const alerta = result.adaptiveAlerts[0];
    const disc = alerta.disciplina;
    const firstPendingId = (current.find(a => a.status === 'pendente') || {}).id;
    let idx = -1;
    for (let i = current.length - 1; i >= 0; i--) {
      const a = current[i];
      if (a.id === firstPendingId || a.status !== 'pendente') continue;
      if (a.tipo !== 'teoria' || a.disciplina === disc || a.minutos < 20) continue;
      idx = i; break;
    }
    if (idx >= 0) {
      const old = current[idx];
      const rcount = Math.max(3, Math.round(old.minutos / 4.1));
      const rid = `reforco-${date}-${disc}`;
      const reforco = {
        id: rid, tipo: 'questoes', disciplina: disc, topico_id: null,
        titulo: `Reforço adaptativo — ${disc}`,
        descricao: `${alerta.texto} Esta atividade substitui "${old.titulo}" por ${rcount} questões de reforço em ${disc}.`,
        minutos: old.minutos, questions_count: rcount, aquecimento_revisao: false,
        origem: 'adaptativa', dataOriginal: date, dia: date, status: actStatus(state, rid), synthetic: true,
      };
      current.splice(idx, 1, reforco);
      result.adapted = { disciplina: disc, substituiu: old.titulo, texto: alerta.texto };
      result.droppedIds.push(old.id);
      result.motivos.push(`Reforço adaptativo em ${disc}: ${alerta.texto}`);
    }
  }
  // atualizar status e ordenar: reprogramadas primeiro, depois ordem do plano
  current.forEach(a => { a.status = actStatus(state, a.id); });
  result.activities = current;
  result.minutesTotal = current.reduce((s, a) => s + a.minutos, 0);
  result.minutesDone = current.filter(a => a.status === 'concluida').reduce((s, a) => s + (state.atividades[a.id]?.tempoSeg ? Math.round(state.atividades[a.id].tempoSeg / 60) : a.minutos), 0);
  result.nextPreview = previewNextDay(state, data, date);
  return result;
}

export function previewNextDay(state, data, date) {
  for (let i = 1; i <= 14; i++) {
    const d = addDays(date, i);
    if (d > state.perfil.dataProva) return null;
    const w = getWeek(data, d);
    if (!w) continue;
    if (dayOfWeek(d) === state.perfil.diaLeve) return { date: d, light: true, titulo: 'Dia leve — revisão opcional e descanso' };
    const day = w.dias[d];
    if (day?.atividades?.length) {
      const first = day.atividades.find(a => actStatus(state, a.id) === 'pendente') || day.atividades[0];
      return { date: d, light: false, titulo: first.titulo, minutos: day.minutos };
    }
  }
  return null;
}

// ---------------- Questões ----------------
function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}

export function questionStats(state) {
  const attempts = state.tentativas;
  let total = 0, correct = 0;
  const byDisc = {};
  const byQuestion = {};
  for (const [qid, list] of Object.entries(attempts)) {
    for (const a of list) {
      total++; if (a.correta) correct++;
      const q = state.__qById?.get(qid);
      const disc = q?.disciplina || 'Outros';
      byDisc[disc] = byDisc[disc] || { total: 0, correct: 0 };
      byDisc[disc].total++; if (a.correta) byDisc[disc].correct++;
      byQuestion[qid] = byQuestion[qid] || { total: 0, correct: 0, last: null };
      byQuestion[qid].total++; if (a.correta) byQuestion[qid].correct++;
      byQuestion[qid].last = a;
    }
  }
  return { total, correct, accuracy: total ? correct / total : 0, byDisc, byQuestion };
}

export function topicQuestionCount(data, disciplina, topicoId) {
  if (!disciplina || !topicoId) return 0;
  const top = data.disc[disciplina]?.topicos.find(t => t.id === topicoId);
  if (!top) return 0;
  return data.questoes.questoes.filter(q => q.disciplina === disciplina && q.assunto === top.assunto).length;
}

export function studiedDisciplines(state) {
  const set = new Set();
  for (const s of state.sessoes || []) {
    if (s.tipo === 'teoria' && s.disciplina) set.add(s.disciplina);
  }
  return set;
}

export function pickQuestions(data, state, { disciplina = null, topicoId = null, count = 5, mode = 'pratica', disciplinasPermitidas = null } = {}) {
  const all = data.questoes.questoes;
  const attempts = state.tentativas;
  const lastOf = q => {
    const list = attempts[q.id];
    return list?.length ? list[list.length - 1] : null;
  };
  const sortPool = pool => pool.map(q => {
    const last = lastOf(q);
    let score;
    if (!last) score = 1000; // nunca vista
    else if (!last.correta) score = 700; // errou na última tentativa
    else {
      const days = last.data ? Math.abs(diffDays(todayISO(), last.data)) : 99;
      score = 100 + Math.min(days, 60) * 5; // acertou: quanto mais tempo, maior prioridade
    }
    return { q, score: score + Math.random() * 50 };
  }).sort((a, b) => b.score - a.score).map(x => x.q);

  if (mode === 'simulado') {
    let allowed = all;
    if (disciplinasPermitidas && disciplinasPermitidas.size) allowed = all.filter(q => disciplinasPermitidas.has(q.disciplina));
    if (!allowed.length) return [];
    // No simulado, priorizar questões no formato do PCTO (5 alternativas A–E), se houver quantidade suficiente.
    const fiveOpt = allowed.filter(q => q.origem !== 'autoral' && (q.formato === 'A–E' || (q.opcoes && Object.keys(q.opcoes).length === 5)));
    if (fiveOpt.length >= count) allowed = fiveOpt;
    // pesos oficiais apenas entre as disciplinas permitidas, limitados pelo banco
    const weightSum = Object.entries(data.disc).filter(([d]) => allowed.some(q => q.disciplina === d)).reduce((s, [, info]) => s + info.peso, 0) || 1;
    const quotas = {};
    for (const [d, info] of Object.entries(data.disc)) {
      const bank = allowed.filter(q => q.disciplina === d).length;
      if (!bank) continue;
      quotas[d] = Math.min(bank, Math.round((info.peso / weightSum) * count));
    }
    let chosen = [];
    for (const d of Object.keys(quotas)) {
      if (quotas[d] <= 0) continue;
      const pool = shuffle(allowed.filter(q => q.disciplina === d));
      chosen.push(...pool.slice(0, quotas[d]));
    }
    if (chosen.length < count) {
      const chosenIds = new Set(chosen.map(q => q.id));
      const rest = shuffle(allowed.filter(q => !chosenIds.has(q.id)));
      chosen.push(...rest.slice(0, count - chosen.length));
    }
    return chosen.slice(0, count);
  }

  const poolDisc = disciplina ? all.filter(q => q.disciplina === disciplina) : all;
  if (!poolDisc.length) return [];
  // 1) tenta começar pelas questões do tópico que está sendo estudado hoje
  if (disciplina && topicoId) {
    const top = data.disc[disciplina]?.topicos.find(t => t.id === topicoId);
    if (top) {
      const topicPool = poolDisc.filter(q => q.assunto === top.assunto);
      if (topicPool.length) {
        const first = sortPool(topicPool).slice(0, count);
        if (first.length >= count) return first;
        const rest = sortPool(poolDisc.filter(q => !first.some(f => f.id === q.id)));
        return [...first, ...rest.slice(0, count - first.length)];
      }
    }
  }
  // 2) fallback: questões da disciplina (ou de todas, na prática livre)
  return sortPool(poolDisc).slice(0, count);
}

export function bankCount(data, disciplina) {
  return data.questoes.questoes.filter(q => q.disciplina === disciplina).length;
}

// ---------------- Tentativas, erros e revisões ----------------
export function recordAttempt(state, data, question, resposta, correta, causa, date = todayISO()) {
  const qid = question.id;
  if (!state.tentativas[qid]) state.tentativas[qid] = [];
  state.tentativas[qid].push({ data: date, resposta, correta, causa: correta ? null : (causa || 'conteudo'), confianca: null });
  if (!correta) {
    state.erros[qid] = { causa: causa || 'conteudo', ultimaData: date, acertosSeguidos: 0, resolvido: false };
    // (re)agendar revisão da questão em D1
    state.revisoes = state.revisoes.filter(r => !(r.tipo === 'questao' && r.refId === qid && r.status === 'pendente'));
    state.revisoes.push({
      id: `rev-q-${qid}-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
      tipo: 'questao', refId: qid, disciplina: question.disciplina,
      titulo: `Questão ${question.id.replace('pcma26-', 'PC-MA Q')} — ${question.assunto}`,
      prompt: 'Refaça esta questão sem consultar e explique a regra/alternativa correta em voz alta.',
      criadaEm: date, devidaEm: addDays(date, 1), intervalo: 1, etapa: 0, status: 'pendente',
    });
  } else if (state.erros[qid] && !state.erros[qid].resolvido) {
    state.erros[qid].acertosSeguidos = (state.erros[qid].acertosSeguidos || 0) + 1;
    if (state.erros[qid].acertosSeguidos >= 2) {
      state.erros[qid].resolvido = true;
      state.revisoes = state.revisoes.filter(r => !(r.tipo === 'questao' && r.refId === qid && r.status === 'pendente'));
    }
  }
}

export function scheduleTopicReview(state, data, activity, date = todayISO()) {
  if (activity.tipo !== 'teoria' || !activity.topico_id || !activity.disciplina) return;
  if (state.revisoes.some(r => r.tipo === 'topico' && r.refId === activity.topico_id && r.status === 'pendente')) return;
  const disc = data.disc[activity.disciplina];
  const top = disc?.topicos.find(t => t.id === activity.topico_id);
  if (!top) return;
  state.revisoes.push({
    id: `rev-t-${activity.topico_id}-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
    tipo: 'topico', refId: activity.topico_id, disciplina: activity.disciplina,
    titulo: `${activity.disciplina} — ${top.assunto}`,
    prompt: 'Explique em voz alta os pontos principais deste tópico, sem consultar. Depois confira no material e marque como foi.',
    criadaEm: date, devidaEm: addDays(date, 1), intervalo: 1, etapa: 0, status: 'pendente',
  });
}

export function completeActivity(state, data, activity, { tempoSeg = 0, nota = null, date = todayISO() } = {}) {
  state.atividades[activity.id] = {
    status: 'concluida', completedAt: new Date().toISOString(), tempoSeg: Math.round(tempoSeg || 0), nota,
    origem: activity.origem || 'plano', dataOriginal: activity.dataOriginal || activity.dia || date,
  };
  state.sessoes.push({ data: date, activityId: activity.id, tipo: activity.tipo, disciplina: activity.disciplina || null, tempoSeg: Math.round(tempoSeg || 0), minutos: activity.minutos });
  if (activity.tipo === 'teoria') scheduleTopicReview(state, data, activity, date);
}

export function skipActivity(state, activity, date = todayISO()) {
  state.atividades[activity.id] = { ...(state.atividades[activity.id] || {}), status: 'pulada', skippedAt: new Date().toISOString() };
}

export function getDueReviews(state, date = todayISO()) {
  return state.revisoes.filter(r => r.status === 'pendente' && r.devidaEm <= date).sort((a, b) => (a.devidaEm < b.devidaEm ? -1 : 1));
}

export function completeReview(state, reviewId, rating, date = todayISO()) {
  const r = state.revisoes.find(x => x.id === reviewId);
  if (!r) return;
  if (rating === 'dificil') { r.etapa = 0; r.intervalo = 1; r.devidaEm = addDays(date, 1); }
  else {
    const add = rating === 'facil' ? 2 : 1;
    r.etapa = Math.min(5, (r.etapa || 0) + add);
    r.intervalo = [1, 3, 7, 14, 30, 60][r.etapa];
    r.devidaEm = addDays(date, r.intervalo);
    if (r.etapa >= 5) r.status = 'arquivada';
  }
  r.ultimaRevisao = date;
  r.ultimoResultado = rating;
}

// ---------------- NPD e estatísticas ----------------
export function calcNPD(NC, NE, TL) {
  if (!TL || TL <= 0) return 0;
  const npd = Number(NC) - (4 * Number(NE || 0)) / Number(TL);
  return Math.max(0, Math.round(npd * 100) / 100);
}

export function getAdaptiveAlerts(state, data, date = todayISO()) {
  const alerts = [];
  const qmap = data.qById;
  const cutoff = addDays(date, -14);
  const byDisc = {};
  for (const [qid, list] of Object.entries(state.tentativas)) {
    const q = qmap.get(qid);
    if (!q) continue;
    for (const a of list) {
      if (a.data && a.data < cutoff) continue;
      byDisc[q.disciplina] = byDisc[q.disciplina] || { n: 0, ok: 0 };
      byDisc[q.disciplina].n++; if (a.correta) byDisc[q.disciplina].ok++;
    }
  }
  for (const [disc, s] of Object.entries(byDisc)) {
    if (s.n >= 5 && s.ok / s.n < 0.5) {
      alerts.push({ tipo: 'desempenho', disciplina: disc, texto: `Acerto de ${Math.round(100 * s.ok / s.n)}% em ${disc} nas últimas 2 semanas (${s.ok}/${s.n}). Reforço recomendado: revise os erros antes de avançar.` });
    }
  }
  return alerts;
}

export function getProgress(state, data, date = todayISO()) {
  const all = getAllActivities(data);
  const past = all.filter(a => a.dia <= date);
  let plannedMin = 0, doneMin = 0, doneCount = 0, totalCount = 0;
  for (const a of past) {
    totalCount++;
    const st = state.atividades[a.id];
    plannedMin += a.minutos;
    if (st?.status === 'concluida') {
      doneCount++;
      doneMin += a.minutos;
    }
  }
  const attempts = Object.values(state.tentativas).flat();
  const correct = attempts.filter(a => a.correta).length;
  // streak
  const doneDates = new Set(all.filter(a => state.atividades[a.id]?.status === 'concluida').map(a => a.dia));
  let streak = 0, cursor = date;
  if (!doneDates.has(cursor)) cursor = addDays(cursor, -1);
  while (doneDates.has(cursor)) { streak++; cursor = addDays(cursor, -1); }
  const byDisc = {};
  for (const a of past) {
    if (!a.disciplina || !data.disc[a.disciplina]) continue;
    byDisc[a.disciplina] = byDisc[a.disciplina] || { planned: 0, done: 0 };
    byDisc[a.disciplina].planned += a.minutos;
    const st = state.atividades[a.id];
    if (st?.status === 'concluida') byDisc[a.disciplina].done += a.minutos;
  }
  const redacoes = state.redacoes;
  const bestNPD = redacoes.length ? Math.max(...redacoes.map(r => r.npd || 0)) : 0;
  const avgNPD = redacoes.length ? redacoes.reduce((s, r) => s + (r.npd || 0), 0) / redacoes.length : 0;
  const dueReviews = getDueReviews(state, date).length;
  return {
    plannedMin, doneMin, doneCount, totalCount, adherence: totalCount ? doneCount / totalCount : 0,
    questions: attempts.length, correct, accuracy: attempts.length ? correct / attempts.length : 0,
    streak, byDisc, redacoes: redacoes.length, bestNPD, avgNPD, dueReviews,
  };
}

export function getNextActivity(activities) {
  return activities.find(a => a.status === 'pendente') || null;
}
