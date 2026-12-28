// Aplicativo PCTO Hoje — SPA local-first, sem dependências externas.
import { EMOJI, TIPO_CHIP, TIPO_LABEL, icon } from './icons.js';
import {
  buildTodayPlan, bankCount, calcNPD, completeActivity, completeReview, getDueReviews, getProgress,
  getWeek, loadData, pickQuestions, priorityOf, recordAttempt, studiedDisciplines, topicQuestionCount,
} from './engine.js';
import {
  addDays, diffDays, esc, exportState, formatDateLong, formatDateShort, formatMinutes, formatTime,
  importState, loadState, resetState, saveState, todayISO,
} from './store.js';

let DATA = null;
let state = null;
let route = { name: 'today' };
let session = null; // sessão de atividade aberta { act, resumeAt, accumulatedMs, paused }
let sessions = {};  // por activityId
let quiz = null;
let redacaoDraft = null;
let redacaoResultado = null;
let tafDraft = {};
let toastTimer = null;
let viewEl, navEl, sideNavEl;

const TABS = [
  { id: 'today', label: 'Hoje', icon: 'home' },
  { id: 'questoes', label: 'Questões', icon: 'list' },
  { id: 'review', label: 'Revisão', icon: 'repeat' },
  { id: 'redacao', label: 'Redação', icon: 'pen' },
  { id: 'mais', label: 'Mais', icon: 'more' },
];

function navigate(r) {
  if (typeof r === 'string') r = { name: r };
  route = r;
  if (r.name !== 'activity') { /* mantém sessões salvas em memória */ }
  if (r.name !== 'quiz') { /* quiz só vive enquanto rota */ }
  if (r.name !== 'redacao' && r.name !== 'activity') redacaoResultado = null;
  render();
  window.scrollTo({ top: 0, behavior: 'instant' });
}

function toast(msg) {
  const el = document.getElementById('toast');
  if (!el) return;
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2600);
}

function mostrarFallbackCopia(txt) {
  let box = document.getElementById('copy-fallback');
  if (!box) {
    box = document.createElement('div');
    box.id = 'copy-fallback';
    box.className = 'copy-fallback';
    box.innerHTML = `<div class="copy-card"><strong>Copiar manualmente</strong><p class="xs muted" style="margin:4px 0 8px">O navegador bloqueou a cópia automática. Selecione o texto abaixo e pressione Ctrl+C (ou Cmd+C).</p><textarea class="textarea" id="copy-fallback-text" readonly style="min-height:160px"></textarea><div class="btn-row" style="margin-top:10px"><button class="btn btn-sm" data-action="close-copy-fallback">Fechar</button></div></div>`;
    document.body.appendChild(box);
  }
  const area = document.getElementById('copy-fallback-text');
  area.value = txt;
  box.classList.add('show');
  setTimeout(() => { area.focus(); area.select(); }, 30);
}

async function copiarTexto(txt) {
  try {
    if (navigator.clipboard?.writeText) { await navigator.clipboard.writeText(txt); return true; }
  } catch (e) { /* tenta o fallback abaixo */ }
  try {
    const ta = document.createElement('textarea');
    ta.value = txt; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    const ok = document.execCommand('copy');
    document.body.removeChild(ta);
    return ok;
  } catch (e) { return false; }
}

function save() { saveState(state); }

function navActive() {
  if (['activity', 'quiz'].includes(route.name)) {
    if (quiz?.origem === 'questoes') return 'questoes';
    return 'today';
  }
  if (['taf', 'evolucao', 'avisos', 'conteudo', 'ajustes', 'cronograma', 'materiais', 'concurso', 'apostila'].includes(route.name)) return 'mais';
  return route.name;
}

function renderNav() {
  const active = navActive();
  navEl.innerHTML = TABS.map(t => `
    <button class="nav-item ${active === t.id ? 'active' : ''}" data-action="nav" data-route="${t.id}" aria-label="${t.label}">
      ${icon(t.icon)}<span>${t.label}</span>
    </button>`).join('');
  if (sideNavEl) {
    const groups = [
      { label: 'Estudar', items: [
        { route: 'today', label: 'Hoje', icon: 'home' }, { route: 'questoes', label: 'Questões', icon: 'list' },
        { route: 'review', label: 'Revisão', icon: 'repeat' }, { route: 'redacao', label: 'Redação', icon: 'pen' },
        { route: 'apostila', label: 'Apostila', icon: 'book' },
      ] },
      { label: 'Planejar', items: [
        { route: 'cronograma', label: 'Cronograma', icon: 'calendar' }, { route: 'taf', label: 'TAF', icon: 'target' },
        { route: 'evolucao', label: 'Evolução', icon: 'chart' }, { route: 'materiais', label: 'Materiais', icon: 'library' },
      ] },
      { label: 'Apoio', items: [
        { route: 'concurso', label: 'Meu concurso', icon: 'flag' },
        { route: 'conteudo', label: 'Mapa de conteúdo', icon: 'book' }, { route: 'avisos', label: 'Avisos oficiais', icon: 'bell' },
        { route: 'ajustes', label: 'Ajustes', icon: 'settings' },
      ] },
    ];
    const sideActive = route.name === 'quiz' || route.name === 'activity' ? (quiz?.origem === 'questoes' ? 'questoes' : 'today') : route.name;
    sideNavEl.innerHTML = groups.map(g => `<div class="side-group">
      <div class="sidebar-section-label">${g.label}</div>
      ${g.items.map(it => `<button class="side-btn ${sideActive === it.route ? 'active' : ''}" data-action="nav" data-route="${it.route}">${icon(it.icon)}<span>${it.label}</span></button>`).join('')}
    </div>`).join('');
  }
}

function discInfo(nome) { return DATA.disc[nome] || null; }
function discEmoji(nome) { const d = discInfo(nome); return d ? (EMOJI[d.icone] || '📘') : '📌'; }
function actChip(a) { return `<span class="${TIPO_CHIP[a.tipo] || 'chip'}">${TIPO_LABEL[a.tipo] || a.tipo}</span>`; }

function renderResumoBox(disciplina, open = false) {
  const r = DATA.resumos?.resumos?.[disciplina];
  if (!r) return '';
  return `<details class="accordion resumo-essencial" ${open ? 'open' : ''}>
    <summary>📌 Resumo essencial — ${esc(disciplina)}</summary>
    <div class="accordion-body">
      <ul class="resumo-list">${r.essencial.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
      <p class="small muted mt-12"><strong>Como a banca costuma cobrar:</strong> ${esc(r.como_cai)}</p>
      <p class="xs muted mt-8"><strong>Palavras-chave:</strong> ${esc(r.keywords)}</p>
      <p class="xs muted mt-8">Resumo de apoio elaborado pela equipe (28/12/2026). Não substitui a lei seca, o edital nem o material indicado.</p>
    </div>
  </details>`;
}

function topbar(title = null) {
  return `<header class="topbar">
    <div class="brand">
      <div class="brand-mark">PCTO</div>
      <div class="brand-text"><small>Central de preparação</small><strong>${esc(title || 'Oficial Investigador · TO')}</strong></div>
    </div>
    <button class="icon-btn" data-action="nav" data-route="ajustes" aria-label="Ajustes">${icon('settings')}</button>
  </header>`;
}

// ======================= HOJE =======================
function renderTodaySide(plan, p, date) {
  const due = getDueReviews(state, date);
  const week = plan.week;
  const dow = new Date(date + 'T12:00:00').getDay();
  const runMin = week ? tafRunInfo(week).runMin : 30;
  const tafToday = dow === 0 ? 'Flexões e abdominais (série leve) — sem corrida'
    : dow === 3 ? `Flexões/abdominais + corrida da semana (${runMin} min)`
    : 'Flexões e abdominais (5–8 min)';
  return `
    <div class="card side-card">
      <div class="eyebrow">Revisões de hoje</div>
      <h3 class="mt-8">${due.length ? `${due.length} para revisar` : 'Tudo em dia'}</h3>
      ${due.length ? `<div class="side-list mt-8">${due.slice(0, 3).map(r => `<div class="small muted">• ${esc(r.titulo)}</div>`).join('')}${due.length > 3 ? `<div class="xs muted">+ ${due.length - 3} item(ns)</div>` : ''}</div>` : `<p class="small muted mt-8">Nenhuma revisão vencida hoje. Os tópicos estudados voltam em D1, D3 e D7.</p>`}
      <button class="btn btn-secondary btn-sm btn-block mt-12" data-action="nav" data-route="review">${due.length ? 'Revisar agora' : 'Abrir revisão'}</button>
    </div>
    <div class="card side-card">
      <div class="eyebrow">TAF de hoje</div>
      <h3 class="mt-8" style="font-size:.98rem">${esc(tafToday)}</h3>
      <p class="small muted mt-8">Sua corrida é só 1x por semana, na quarta-feira. No domingo, a série é leve.</p>
      <button class="btn btn-secondary btn-sm btn-block mt-12" data-action="nav" data-route="taf">Abrir TAF</button>
    </div>
    <div class="card side-card">
      <div class="eyebrow">${week ? `Semana ${week.semana} · ${esc(week.fase)}` : 'Plano'}</div>
      <p class="small muted mt-8">${week ? esc(week.foco.replace(/;/g, ' · ')) : 'Sem semana correspondente.'}</p>
      <button class="btn btn-secondary btn-sm btn-block mt-12" data-action="nav" data-route="cronograma">Ver cronograma completo</button>
    </div>
    <div class="card side-card">
      <div class="eyebrow">Atalhos de estudo</div>
      <div class="side-links mt-8">
        <button class="side-link" data-action="nav" data-route="apostila">${icon('book')} Apostila (123 tópicos)</button>
        <button class="side-link" data-action="nav" data-route="materiais">${icon('library')} Materiais verificados</button>
        <button class="side-link" data-action="nav" data-route="questoes">${icon('list')} Praticar questões</button>
        <button class="side-link" data-action="nav" data-route="conteudo">${icon('book')} Mapa de conteúdo</button>
      </div>
    </div>`;
}
function renderToday() {
  const date = todayISO();
  const plan = buildTodayPlan(state, DATA, date);
  const p = getProgress(state, DATA, date);
  const perfil = state.perfil;
  let html = topbar();

  if (plan.beforeStart) {
    html += `<div class="card empty-state"><span class="big-emoji">📅</span><h2>O plano começa em ${formatDateShort(perfil.dataInicio)}</h2><p class="muted mt-8">Configure a data de início em Ajustes se quiser começar antes.</p></div>`;
    return html;
  }
  if (plan.afterExam) {
    html += `<div class="card">
      <span class="chip chip-ok">Pós-prova</span>
      <h2 class="mt-8">Período de provas concluído</h2>
      <p class="muted mt-8">O plano de 17 semanas terminou em ${formatDateShort(perfil.dataProva)}. Agora é hora de manter o TAF, acompanhar gabaritos e preparar a documentação das próximas etapas.</p>
      <div class="divider"></div>
      <h3>Checklist pós-prova</h3>
      <ul class="small muted" style="padding-left:18px;margin:8px 0 0">
        <li>Manter o treino de TAF (flexões/abdominais todos os dias + uma corrida por semana) e acompanhar editais de convocação.</li>
        <li>Organizar documentos da investigação social (FIC e certidões dos últimos 5 anos).</li>
        <li>Revisar condições de saúde do item 10.15 e laudos para exames médicos.</li>
        <li>Acompanhar gabaritos, recursos e resultado (provável 24/05/2027).</li>
        <li>Preparar disponibilidade integral para o curso de formação em Palmas/TO.</li>
      </ul>
      <div class="btn-row mt-16"><button class="btn btn-secondary" data-action="nav" data-route="evolucao">Ver evolução</button><button class="btn btn-secondary" data-action="nav" data-route="taf">Abrir TAF</button></div>
    </div>`;
    return html;
  }

  const doneCount = plan.activities.filter(a => a.status === 'concluida').length;
  const totalCount = plan.activities.length;
  const minutesDone = plan.activities.filter(a => a.status === 'concluida').reduce((s, a) => s + a.minutos, 0);
  const pct = totalCount ? Math.round((doneCount / totalCount) * 100) : (plan.isSunday ? 100 : 0);
  const nextAct = plan.activities.find(a => a.status === 'pendente') || null;
  const studyMin = perfil.tempoDiarioMin || plan.minutesTotal;

  if (perfil.onboarding) {
    html += `<div class="card card-soft" style="border-color:#e8c9a8;background:#fff8ef">
      <div class="eyebrow" style="color:#9a4a12">Bem-vindo · foco total em Oficial Investigador</div>
      <h2 class="mt-8">Sua única pergunta: o que fazer hoje?</h2>
      <p class="small muted mt-8">Este app é exclusivo para o cargo de <strong>Oficial Investigador de Polícia Civil (PC/TO)</strong>. O plano já está montado com 17 semanas até a prova (25/04/2027, provável), 2h30 por dia, pesos do edital, <strong>apostila própria de 123 tópicos</strong>, 156 questões (132 oficiais do Cebraspe + 24 autorais identificadas), 58 materiais verificados, resumos e 24 redações com correção assistida. Abra a atividade atual, estude e conclua — o app registra seu progresso, agenda revisões e adapta o dia quando você atrasa.</p>
      <div class="btn-row mt-12"><button class="btn btn-sm" data-action="dismiss-onboarding">Entendi, começar</button><button class="btn btn-sm btn-secondary" data-action="nav" data-route="concurso">Ver meu concurso</button></div>
    </div>`;
  }

  html += `<section class="card card-brand today-hero">
    <div class="today-hero-top">
      <div>
        <div class="eyebrow">O que eu preciso fazer hoje?</div>
        <h1>${formatDateLong(date)}</h1>
        ${plan.week ? `<div class="chip-row" style="margin-top:10px"><span class="chip" style="background:rgba(255,255,255,.15);color:#fff">Semana ${plan.week.semana} · ${plan.week.fase.split(' ')[0]}</span>${plan.isSunday ? '<span class="chip" style="background:rgba(255,255,255,.15);color:#fff">Dia leve</span>' : ''}</div>` : ''}
      </div>
      <div class="time-pill"><small>tempo</small><strong>${plan.isSunday ? 'livre' : formatMinutes(studyMin)}</strong></div>
    </div>
    ${plan.isSunday ? `<div class="progress-block"><div class="progress-meta"><span>Dia leve: revisão opcional e descanso</span><span>${plan.dueReviews} revisão(ões) pendente(s)</span></div></div>` : `
    <div class="progress-block">
      <div class="progress-track on-brand"><div class="progress-fill" style="width:${pct}%"></div></div>
      <div class="progress-meta"><span>${doneCount} de ${totalCount} atividades concluídas</span><span>${formatMinutes(minutesDone)} de ${formatMinutes(plan.minutesTotal)}</span></div>
    </div>`}
  </section>`;

  if (plan.week?.marcos?.length && !plan.isSunday) {
    html += `<div class="why-box"><strong>Marco oficial (provável):</strong> ${esc(plan.week.marcos[0])}</div>`;
  }

  for (const a of plan.adaptiveAlerts) {
    html += `<div class="card card-soft" style="border-left:4px solid #d97706"><div class="small"><strong>Ajuste adaptativo:</strong> ${esc(a.texto)}</div></div>`;
  }

  if (plan.overdueCount > 0) {
    html += `<div class="card card-soft" style="border-left:4px solid #c2410c"><div class="small"><strong>Você tem ${plan.overdueCount} atividade(s) atrasada(s) nos últimos dias.</strong> ${plan.pulledCount ? `${plan.pulledCount} foi(ram) reprogramada(s) para hoje e substituiu(íram) conteúdo novo.` : 'Conclua as pendências ou use o dia leve para reorganizar.'}</div></div>`;
  }

  if (plan.isSunday) {
    const due = getDueReviews(state, date);
    html += `<div class="card empty-state">
      <span class="big-emoji">🌿</span>
      <h2>Dia leve</h2>
      <p class="muted mt-8">Hoje não há conteúdo novo nem corrida. Descanse e durma bem.</p>
      <p class="small muted mt-8">💪 Mantenha a série diária de <strong>flexões e abdominais</strong> (5–8 min, leve).</p>
      <div class="btn-row mt-16" style="justify-content:center">
        <button class="btn btn-secondary" data-action="nav" data-route="taf">Abrir TAF</button>
        ${due.length ? `<button class="btn" data-action="nav" data-route="review">Revisar agora (${due.length})</button>` : ''}
      </div>
      ${!due.length ? `<p class="small muted mt-12">Nenhuma revisão vencida. Aproveite o descanso.</p>` : ''}
    </div>`;
  } else if (!plan.activities.length) {
    html += `<div class="card empty-state"><span class="big-emoji">✅</span><h2>Sem atividades para hoje</h2><p class="muted mt-8">Aproveite para revisar ou descansar.</p></div>`;
  } else {
    const cardHTML = (a, isCurrent) => {
      const done = a.status === 'concluida';
      const skipped = a.status === 'pulada';
      const st = state.atividades[a.id];
      const chips = [
        actChip(a),
        a.origem === 'reprogramada' ? `<span class="chip chip-warn">Reprogramada ${formatDateShort(a.dataOriginal)}</span>` : '',
        a.origem === 'adaptativa' ? `<span class="chip chip-accent">Reforço adaptativo</span>` : '',
        done ? `<span class="chip chip-ok">Concluída</span>` : skipped ? `<span class="chip chip-line">Pulada</span>` : '',
      ].filter(Boolean).join('');
      return `<article class="card activity-card ${isCurrent ? 'current' : ''} ${done ? 'done' : ''}">
        <div class="activity-head">
          <div class="activity-title">
            <div class="disc-emoji">${a.disciplina ? discEmoji(a.disciplina) : (a.tipo === 'taf' ? '🏃' : a.tipo === 'redacao' ? '✍️' : a.tipo === 'simulado' ? '⏱️' : '📌')}</div>
            <div>
              <h3>${esc(a.titulo)}</h3>
              <div class="chip-row">${chips}</div>
            </div>
          </div>
        </div>
        ${isCurrent ? `<p class="activity-desc">${esc(a.descricao || '')}</p>` : ''}
        <div class="activity-meta">
          <span class="chip chip-line">${icon('clock')} ${formatMinutes(a.minutos)}</span>
          ${a.questions_count ? `<span class="chip chip-line">${a.questions_count} questões</span>` : ''}
          ${done && st?.tempoSeg ? `<span class="chip chip-line">${formatTime(st.tempoSeg)} estudados</span>` : ''}
        </div>
        ${!done && !skipped ? `<div class="activity-actions">
          <button class="btn ${isCurrent ? '' : 'btn-secondary'}" data-action="open-activity" data-id="${a.id}">${icon('play')} ${isCurrent ? 'Iniciar' : 'Abrir'}</button>
          <button class="btn btn-ghost btn-sm" data-action="skip-activity" data-id="${a.id}">Pular</button>
        </div>` : ''}
        ${isCurrent && a.aquecimento_revisao && plan.dueReviews > 0 ? `<div class="next-hint">${icon('repeat')} Comece com 15 min de revisão espaçada na aba Revisão.</div>` : ''}
      </article>`;
    };

    const current = plan.activities.find(a => a.status === 'pendente') || null;
    const upcoming = plan.activities.filter(a => a.status === 'pendente' && a !== current);
    html += `<div class="section-title"><h2>Plano de hoje</h2><button class="link" data-action="nav" data-route="cronograma">Cronograma completo</button></div>`;
    if (current) {
      html += `<div class="list">${cardHTML(current, true)}</div>`;
      if (upcoming.length) {
        const nx = upcoming[0];
        html += `<div class="card card-soft mt-12" style="display:flex;align-items:center;gap:12px;justify-content:space-between">
          <div class="grow"><div class="eyebrow">Próxima atividade</div><div class="small strong mt-8">${esc(nx.titulo)}</div><div class="xs muted">${esc(TIPO_LABEL[nx.tipo] || nx.tipo)} · ${formatMinutes(nx.minutos)}${nx.questions_count ? ` · ${nx.questions_count} questões` : ''}</div></div>
          <button class="btn btn-sm btn-secondary" data-action="open-activity" data-id="${nx.id}">Abrir</button>
        </div>`;
      }
      const rest = plan.activities.filter(a => a !== current);
      if (rest.length) {
        html += `<details class="accordion mt-12">
          <summary>Ver todas as atividades de hoje <span class="small muted">${plan.activities.length} no total</span></summary>
          <div class="accordion-body"><div class="list">${rest.map(a => cardHTML(a, false)).join('')}</div></div>
        </details>`;
      }
    } else {
      html += `<div class="card card-soft" style="border-color:#b9dfc8;background:#eef8f1">
        <h3>Dia concluído 🎉</h3>
        <p class="small muted mt-8">Você cumpriu o plano de hoje. ${plan.nextPreview ? `A próxima atividade é ${plan.nextPreview.light ? 'no domingo (dia leve)' : `amanhã, ${formatDateShort(plan.nextPreview.date)}`}.` : ''}</p>
      </div>`;
      html += `<details class="accordion mt-12">
        <summary>Atividades de hoje <span class="small muted">${plan.activities.length} concluídas</span></summary>
        <div class="accordion-body"><div class="list">${plan.activities.map(a => cardHTML(a, false)).join('')}</div></div>
      </details>`;
    }
  }

  if (plan.nextPreview) {
    html += `<div class="card card-soft">
      <div class="eyebrow">A seguir</div>
      <div class="small mt-8"><strong>${plan.nextPreview.light ? 'Domingo' : formatDateShort(plan.nextPreview.date)}</strong> · ${esc(plan.nextPreview.titulo)}${plan.nextPreview.minutos ? ` · ${formatMinutes(plan.nextPreview.minutos)}` : ''}</div>
    </div>`;
  }

  if (plan.motivos?.length) {
    html += `<div class="why-box"><strong>Por que isso hoje?</strong><br>${plan.motivos.map(esc).join(' · ')}</div>`;
  }
  return `<div class="today-layout"><div class="today-main">${html}</div><aside class="today-side">${renderTodaySide(plan, p, date)}</aside></div>`;
}

// ======================= ATIVIDADE =======================
function getOrCreateSession(act) {
  if (sessions[act.id]) { session = sessions[act.id]; session.act = act; return session; }
  session = { act, accumulatedMs: 0, resumeAt: Date.now(), paused: false };
  sessions[act.id] = session;
  return session;
}
function sessionElapsedMs() {
  if (!session) return 0;
  return session.accumulatedMs + (session.paused ? 0 : Date.now() - session.resumeAt);
}

function openActivity(id) {
  const plan = buildTodayPlan(state, DATA, todayISO());
  let act = plan.activities.find(a => a.id === id);
  if (!act) {
    // pode ser de outro dia (revisão etc.)
    act = findActivityAnyDay(id);
  }
  if (!act) { toast('Atividade não encontrada.'); return; }
  if (act.tipo === 'questoes' || act.tipo === 'simulado') {
    startActivityQuiz(act);
    return;
  }
  if (act.tipo === 'redacao') {
    initRedacaoDraft(act);
    navigate({ name: 'activity', act });
    return;
  }
  getOrCreateSession(act);
  navigate({ name: 'activity', act });
}

function findActivityAnyDay(id) {
  for (const s of DATA.plano.semanas) {
    for (const [d, info] of Object.entries(s.dias)) {
      for (const a of info.atividades) if (a.id === id) return { ...a, dia: d, semana: s.semana, fase: s.fase };
    }
  }
  return null;
}

function timerBarHTML() {
  return `<div class="timer-bar">
    <div><div class="eyebrow">Tempo nesta atividade</div><div class="timer-display" id="timer-display">00:00</div></div>
    <div class="timer-actions">
      <button class="btn btn-secondary btn-sm" data-action="pause-session">${session?.paused ? 'Retomar' : 'Pausar'}</button>
    </div>
  </div>`;
}

function completeCurrentActivity() {
  if (!session) return;
  const act = session.act;
  const sec = Math.round(sessionElapsedMs() / 1000);
  const nota = (state.notas?.[act.id] || '').trim();
  if (nota && act.topico_id) {
    state.resumos = state.resumos || {};
    state.resumos[act.topico_id] = { texto: nota, data: todayISO(), titulo: act.titulo, disciplina: act.disciplina || '' };
  }
  completeActivity(state, DATA, act, { tempoSeg: sec });
  save();
  delete sessions[act.id];
  session = null;
  toast(nota ? 'Atividade concluída. Resumo salvo para a revisão!' : 'Atividade concluída. Próxima à frente!');
  navigate('today');
}

function renderActivity() {
  const act = route.act;
  if (!act) return renderToday();
  if (act.tipo === 'questoes' || act.tipo === 'simulado') return quizHTML();
  if (act.tipo === 'redacao') return redacaoHTML(act);
  if (act.tipo === 'taf') return tafActivityHTML(act);

  getOrCreateSession(act);
  const disc = act.disciplina ? discInfo(act.disciplina) : null;
  const top = disc?.topicos.find(t => t.id === act.topico_id);
  const due = getDueReviews(state, todayISO());
  const links = [];
  if (top?.url) links.push({ label: `Fonte: ${top.fonte || 'material'}`, url: top.url });
  if (disc?.materiais) for (const [label, url] of disc.materiais) links.push({ label, url });
  // remover duplicatas por url
  const seen = new Set();
  const uniqLinks = links.filter(l => { if (seen.has(l.url)) return false; seen.add(l.url); return true; }).slice(0, 4);

  let inner = `<button class="back-btn" data-action="nav" data-route="today">${icon('back')} Voltar para Hoje</button>
    <div class="card">
      <div class="chip-row">${actChip(act)}${act.disciplina ? `<span class="chip chip-line">${esc(act.disciplina)}</span>` : ''}<span class="chip chip-line">${formatMinutes(act.minutos)}</span></div>
      <h1 class="mt-12">${esc(act.titulo)}</h1>
      <p class="muted mt-8">${esc(act.descricao || '')}</p>
      ${top ? `<div class="divider"></div><div class="small"><strong>O que estudar:</strong> ${esc(top.subtopicos)}</div><div class="small muted mt-8"><strong>Profundidade:</strong> ${top.profundidade}/3 · <strong>Prioridade:</strong> ${disc.prioridade} · <strong>Fonte:</strong> ${esc(top.fonte)}</div>` : ''}
      <div class="mt-16">${timerBarHTML()}</div>
      ${act.aquecimento_revisao && due.length ? `<div class="why-box" style="border-style:solid;background:var(--brand-soft)"><strong>Aquecimento (15 min):</strong> você tem ${due.length} revisão(ões) vencida(s). <button class="btn btn-sm btn-secondary" style="margin-left:6px" data-action="nav-review">Abrir revisão</button></div>` : ''}
      ${act.disciplina ? `<div class="why-box mt-16"><strong>Apostila — ${esc(act.disciplina)}:</strong> ${top ? `teoria do tópico “${esc(top.assunto)}”, com pontos-chave e fonte oficial.` : 'teoria da disciplina organizada tópico a tópico.'} <button class="btn btn-sm btn-secondary" style="margin-left:6px" data-action="open-apostila" data-disc="${esc(act.disciplina)}"${act.topico_id ? ` data-topico="${esc(act.topico_id)}"` : ''}>Abrir teoria ${icon('book')}</button></div>` : ''}
      ${act.disciplina ? `<div class="mt-12">${renderResumoBox(act.disciplina, true)}</div>` : ''}
      <div class="divider"></div>
      <h3>Roteiro da atividade</h3>
      <ol class="small muted" style="padding-left:18px;margin:8px 0 0;line-height:1.7">
        <li>Leia/estude o conteúdo indicado com atenção (sem copiar).</li>
        <li>Feche o material e escreva um resumo de 3–5 linhas ou explique em voz alta.</li>
        <li>Crie 2 flashcards (pergunta/resposta) sobre os pontos mais difíceis.</li>
        <li>Marque a dificuldade percebida e conclua a atividade.</li>
      </ol>
      <div class="field mt-16">
        <label for="nota-teoria">Seu resumo / anotação (salvo automaticamente)</label>
        <textarea class="textarea" id="nota-teoria" data-input="nota-teoria" placeholder="Escreva 3–5 linhas com suas palavras e 2 flashcards (pergunta → resposta)...">${esc(state.notas?.[act.id] || '')}</textarea>
        <span class="xs muted">Fica salvo neste dispositivo e aparece na revisão do tópico para você conferir depois.</span>
      </div>
      <div class="divider"></div>
      <h3>Material de estudo</h3>
      ${uniqLinks.length ? `<div class="link-list">${uniqLinks.map(l => `<a class="link-pill" href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.label)} ${icon('external')}</a>`).join('')}</div>` : `<p class="small muted mt-8">Sem link direto para este tópico. Veja a aba Materiais ou o Mapa de conteúdo. <button class="btn btn-sm btn-secondary" data-action="nav" data-route="materiais">Abrir Materiais</button></p>`}</div>
      ${act.pratica === 'resumo_ativo' ? `<div class="why-box"><strong>Sem banco de questões oficiais suficiente:</strong> use resumo ativo e autoexplicação. Considere complementar com questões de plataforma, sempre identificando a origem.</div>` : ''}
      <div class="divider"></div>
      <div class="field"><label for="nota-ativ">Dificuldade percebida (opcional)</label>
        <select class="select" id="nota-ativ"><option value="">—</option><option value="facil">Fácil</option><option value="media">Média</option><option value="dificil">Difícil</option></select>
      </div>
      <button class="btn btn-lg btn-block" data-action="complete-activity">${icon('check')} Concluir atividade</button>
    </div>`;
  return inner;
}

// ======================= QUIZ =======================
function makeQuiz({ questions, title, activityId = null, origem = 'questoes', instant = true, countPlanned = null, returnTo = null, scopeNote = '' }) {
  return {
    questions, title, activityId, origem, instant, idx: 0,
    selected: {}, confirmed: {}, causes: {}, recorded: new Set(),
    finished: false, completed: false, startedAt: Date.now(), elapsedSec: 0,
    countPlanned: countPlanned || questions.length,
    skippedMissing: Math.max(0, (countPlanned || questions.length) - questions.length),
    returnTo: returnTo || (activityId ? 'today' : origem === 'review' ? 'review' : 'questoes'),
    scopeNote,
  };
}

function startActivityQuiz(act) {
  const count = act.questions_count || 5;
  const mode = act.tipo === 'simulado' ? 'simulado' : 'pratica';
  const topicN = act.tipo === 'questoes' && act.disciplina ? topicQuestionCount(DATA, act.disciplina, act.topico_id) : 0;
  const qs = pickQuestions(DATA, state, { disciplina: act.disciplina, topicoId: act.topico_id, count, mode });
  if (!qs.length) { toast('Sem questões disponíveis no banco.'); return; }
  let scopeNote = '';
  if (act.synthetic) {
    scopeNote = 'Reforço adaptativo: questões da disciplina escolhidas a partir do seu baixo desempenho recente.';
  } else if (act.tipo === 'questoes') {
    const top = DATA.disc[act.disciplina]?.topicos.find(t => t.id === act.topico_id);
    scopeNote = topicN > 0
      ? `Foco no tópico estudado: ${Math.min(count, topicN)} questão(ões) de "${top?.assunto || 'tópico'}" + complemento da disciplina ${act.disciplina}.`
      : `O banco ainda não tem questão específica de "${top?.assunto || 'deste tópico'}"; estas questões são da disciplina ${act.disciplina}.`;
  } else {
    scopeNote = 'Simulado geral: distribuição por pesos do edital, limitada ao banco oficial disponível.';
  }
  quiz = makeQuiz({ questions: qs, title: act.titulo, activityId: act.id, origem: act.tipo === 'simulado' ? 'today' : 'questoes', instant: act.tipo !== 'simulado', countPlanned: count, returnTo: 'today', scopeNote });
  quiz.act = act;
  if (count > qs.length) toast(`Banco oficial tem ${qs.length} questão(ões) disponível(is) para esta atividade.`);
  navigate({ name: 'quiz' });
}

function startFreeQuiz(disciplina, count) {
  const qs = pickQuestions(DATA, state, { disciplina, count, mode: 'pratica' });
  if (!qs.length) { toast('Não há questões oficiais suficientes nesta disciplina ainda.'); return; }
  quiz = makeQuiz({ questions: qs, title: disciplina ? `Prática — ${disciplina}` : 'Prática livre', origem: 'questoes', instant: true, countPlanned: count, scopeNote: `Prática livre de ${disciplina || 'todas as disciplinas'} — prioriza questões ainda não vistas e erros anteriores.` });
  if (count > qs.length) toast(`Disponível no banco: ${qs.length} questão(ões) desta disciplina.`);
  navigate({ name: 'quiz' });
}

function startSimulado(count, escopo = 'geral') {
  let allowed = null;
  if (escopo === 'estudadas') {
    const studied = studiedDisciplines(state);
    if (!studied.size) { toast('Conclua alguma atividade de teoria primeiro para montar o simulado das disciplinas estudadas.'); return; }
    allowed = studied;
  }
  const qs = pickQuestions(DATA, state, { count, mode: 'simulado', disciplinasPermitidas: allowed });
  if (!qs.length) { toast('Banco insuficiente para simulado.'); return; }
  const title = escopo === 'estudadas' ? `Simulado — disciplinas estudadas (${count} questões)` : `Simulado — ${count} questões`;
  const scopeNote = escopo === 'estudadas'
    ? `Somente disciplinas já estudadas: ${[...studiedDisciplines(state)].join(', ')}.`
    : 'Simulado geral: distribuição por pesos do edital, como na prova, limitada ao banco oficial disponível.';
  quiz = makeQuiz({ questions: qs, title, origem: 'questoes', instant: false, countPlanned: count, scopeNote });
  if (qs.length < count) toast(`O banco tem ${qs.length} questões disponíveis para este escopo; o simulado usará todas.`);
  navigate({ name: 'quiz' });
}

function startDiagnostico() {
  const count = 20;
  const qs = pickQuestions(DATA, state, { count, mode: 'simulado' });
  if (!qs.length) { toast('Banco insuficiente para o diagnóstico.'); return; }
  quiz = makeQuiz({
    questions: qs, title: 'Diagnóstico inicial — 20 questões', origem: 'questoes', instant: true,
    countPlanned: count, returnTo: 'questoes',
    scopeNote: 'Diagnóstico inicial: 20 questões oficiais A–E para medir seu ponto de partida por disciplina. Responda sem consultar; o resultado alimenta os alertas e o reforço adaptativo.',
  });
  quiz.isDiagnostico = true;
  navigate({ name: 'quiz' });
}

function startQuizWithQuestions(questions, title = 'Refazer questão') {
  if (!questions.length) return;
  quiz = makeQuiz({ questions, title, origem: 'review', instant: true, countPlanned: questions.length, returnTo: 'review' });
  navigate({ name: 'quiz' });
}

function exitQuiz() {
  const back = quiz?.returnTo || 'today';
  quiz = null;
  navigate(back);
}

function ensureRecorded(q) {
  if (quiz.recorded.has(q.id)) return;
  if (!(q.id in quiz.confirmed) && quiz.instant) return;
  if (!(q.id in quiz.selected)) return;
  const resposta = quiz.selected[q.id];
  const correta = resposta === q.gabarito;
  recordAttempt(state, DATA, q, resposta, correta, correta ? null : (quiz.causes[q.id] || 'conteudo'), todayISO());
  quiz.recorded.add(q.id);
  save();
}

function finishQuiz() {
  if (!quiz) return;
  if (quiz.instant) {
    for (const q of quiz.questions) if (q.id in quiz.confirmed) ensureRecorded(q);
  } else {
    for (const q of quiz.questions) {
      if (q.id in quiz.selected) {
        ensureRecorded(q); // simulado: selected + recorded (confirmed not required because instant=false)
      }
    }
  }
  quiz.finished = true;
  quiz.elapsedSec = Math.round((Date.now() - quiz.startedAt) / 1000);
  if (quiz.isDiagnostico) {
    const byDisc = {};
    for (const q of quiz.questions) {
      byDisc[q.disciplina] = byDisc[q.disciplina] || { total: 0, correct: 0 };
      byDisc[q.disciplina].total++;
      if (quiz.selected[q.id] === q.gabarito) byDisc[q.disciplina].correct++;
    }
    const answered = quiz.questions.filter(q => q.id in quiz.selected).length;
    const correct = quiz.questions.filter(q => quiz.selected[q.id] === q.gabarito).length;
    state.diagnostico = { data: todayISO(), total: quiz.questions.length, answered, correct, byDisc };
    save();
  }
  if (quiz.activityId && !quiz.completed) {
    const act = quiz.act || findActivityAnyDay(quiz.activityId) || route.act;
    if (act) completeActivity(state, DATA, act, { tempoSeg: quiz.elapsedSec });
    quiz.completed = true;
    save();
  }
  render();
}

function quizSummary() {
  const qs = quiz.questions;
  const answered = qs.filter(q => q.id in quiz.selected);
  const correct = answered.filter(q => quiz.selected[q.id] === q.gabarito);
  const pct = answered.length ? Math.round((correct.length / qs.length) * 100) : 0;
  const byDisc = {};
  for (const q of qs) {
    byDisc[q.disciplina] = byDisc[q.disciplina] || { total: 0, correct: 0 };
    byDisc[q.disciplina].total++;
    if (quiz.selected[q.id] === q.gabarito) byDisc[q.disciplina].correct++;
  }
  return { qs, answered, correct, pct, byDisc };
}

function quizHTML() {
  if (!quiz) return renderQuestoesTab();
  if (quiz.finished) {
    const s = quizSummary();
    const wrongList = s.qs.map((q, i) => ({ q, i, chosen: quiz.selected[q.id] || null, ok: quiz.selected[q.id] === q.gabarito }));
    return `<div class="card">
      <div class="eyebrow">Resultado</div>
      <h1 class="mt-8">${s.correct.length} de ${s.qs.length} corretas</h1>
      <p class="muted mt-8">${quiz.title} · ${formatTime(quiz.elapsedSec)} · ${s.answered.length} respondida(s)${s.qs.length - s.answered.length ? ` · ${s.qs.length - s.answered.length} em branco` : ''}</p>
      ${quiz.scopeNote ? `<p class="xs muted mt-8">${esc(quiz.scopeNote)}</p>` : ''}
      <div class="progress-track mt-12"><div class="progress-fill" style="width:${s.pct}%"></div></div>
      <div class="progress-meta"><span>Aproveitamento</span><span>${s.pct}%</span></div>
      ${quiz.isDiagnostico ? `<div class="why-box mt-12"><strong>Diagnóstico registrado.</strong> Seu ponto de partida está salvo por disciplina; a partir de agora o app usa esses dados (e os próximos) para alertar e incluir reforços adaptativos quando o acerto ficar abaixo de 50% em uma disciplina.</div>` : quiz.activityId ? `<div class="why-box mt-12"><strong>Atividade concluída.</strong> As questões erradas foram para a revisão espaçada (D1/D3/D7) e para o caderno de erros.</div>` : `<div class="why-box mt-12">Prática registrada. As questões erradas foram para a revisão espaçada.</div>`}
      <div class="mt-16">
        <h3>Desempenho por disciplina</h3>
        ${Object.entries(s.byDisc).map(([d, v]) => `<div class="bar-row"><div class="bar-label"><span>${discEmoji(d)} ${esc(d)}</span><span>${v.correct}/${v.total}</span></div><div class="bar-track"><div class="bar-fill" style="width:${Math.round(100 * v.correct / v.total)}%"></div></div></div>`).join('')}
      </div>
      <div class="divider"></div>
      <h3>Revisão das questões</h3>
      <div class="list mt-8">
        ${wrongList.map(({ q, i, chosen, ok }) => `<div class="list-item" style="align-items:flex-start">
          <div class="grow"><div class="small strong">Q${i + 1} · ${esc(q.disciplina)} ${ok ? '<span class="chip chip-ok">acertou</span>' : `<span class="chip chip-danger">${chosen ? 'errou' : 'em branco'}</span>`}</div>
          <div class="xs muted mt-8">Sua resposta: <strong>${chosen || '—'}</strong> · Gabarito: <strong>${q.gabarito}</strong></div>
          <div class="xs muted mt-8">${esc(q.enunciado.slice(0, 150))}${q.enunciado.length > 150 ? '…' : ''}</div></div>
        </div>`).join('')}
      </div>
      <div class="btn-row mt-16">
        <button class="btn" data-action="quiz-exit">${quiz.activityId ? 'Voltar para Hoje' : (quiz.returnTo === 'review' ? 'Voltar à revisão' : 'Voltar às questões')}</button>
      </div>
      <p class="xs muted mt-12">Fontes: ${esc([...new Set(quiz.questions.map(q => `${q.prova} (gabarito ${q.status_gabarito})`))].join(' · '))}. Questões oficiais do Cebraspe.</p>
    </div>`;
  }

  const q = quiz.questions[quiz.idx];
  const idx = quiz.idx;
  const total = quiz.questions.length;
  const selected = quiz.selected[q.id];
  const confirmed = !!quiz.confirmed[q.id];
  const revealed = quiz.instant ? confirmed : false;
  const isCorrect = selected === q.gabarito;
  const letters = Object.keys(q.opcoes || {}).filter(L => q.opcoes[L]).sort();
  const opts = letters.map(L => {
    const cls = ['option'];
    if (selected === L) cls.push('selected');
    if (revealed && L === q.gabarito) cls.push('correct');
    if (revealed && selected === L && L !== q.gabarito) cls.push('wrong');
    return `<button class="${cls.join(' ')}" data-action="select-option" data-letter="${L}" ${revealed ? 'disabled' : ''}>
      <span class="letter">${L}</span><span>${esc(q.opcoes[L] || '')}</span></button>`;
  }).join('');
  const dots = quiz.questions.map((qq, i) => `<span class="q-dot ${i === idx ? 'current' : (qq.id in quiz.confirmed || qq.id in quiz.selected ? 'answered' : '')}"></span>`).join('');
  const answeredCount = quiz.questions.filter(qq => qq.id in quiz.confirmed || qq.id in quiz.selected).length;

  let feedback = '';
  if (revealed) {
    feedback = `<div class="feedback ${isCorrect ? 'ok' : 'err'}">
      <h3>${isCorrect ? '✓ Resposta correta' : `✗ Resposta incorreta — gabarito: ${q.gabarito}`}</h3>
      <p>${isCorrect ? 'Bom trabalho. Registre o ponto-chave e siga.' : 'Classifique o motivo do erro para orientar a revisão:'}</p>
      ${!isCorrect ? `<div class="cause-row">${[['conteudo', 'Conteúdo'], ['interpretacao', 'Interpretação'], ['descuido', 'Descuido'], ['chute', 'Chute']].map(([k, l]) => `<button class="cause-btn ${quiz.causes[q.id] === k ? 'active' : ''}" data-action="set-cause" data-cause="${k}">${l}</button>`).join('')}</div>` : ''}
      ${q.comentario ? `<p class="small mt-8"><strong>Comentário:</strong> ${esc(q.comentario)}</p>` : ''}
      ${q.nota_atualizacao ? `<p class="small mt-8" style="background:#fff4e5;border:1px solid #e8c9a8;border-radius:10px;padding:8px 10px"><strong>⚠️ ${esc(q.nota_atualizacao)}</strong></p>` : ''}
      <p class="xs muted mt-8" style="margin-top:8px">Fonte: ${esc(q.prova)} · gabarito ${esc(q.status_gabarito)} · ${esc(q.assunto)}</p>
    </div>`;
  }

  const isLast = idx === total - 1;
  let nav = '';
  if (quiz.instant) {
    nav = confirmed
      ? `<button class="btn" data-action="quiz-next">${isLast ? 'Ver resultado' : 'Próxima questão'} ${icon('arrow')}</button>`
      : `<button class="btn" data-action="quiz-confirm" ${selected ? '' : 'disabled'}>Confirmar resposta</button>`;
  } else {
    nav = `<div class="quiz-nav">
      <button class="btn btn-secondary" data-action="quiz-prev" ${idx === 0 ? 'disabled' : ''}>Anterior</button>
      ${isLast ? `<button class="btn" data-action="quiz-finish">Finalizar simulado</button>` : `<button class="btn" data-action="quiz-next">Próxima ${icon('arrow')}</button>`}
    </div>`;
  }

  return `<div class="quiz-shell">
    <div class="quiz-top">
      <button class="back-btn" data-action="quiz-exit" style="margin:0">${icon('back')} Sair</button>
      <span class="small muted">${quiz.instant ? 'Correção imediata' : 'Sem correção durante o simulado'}</span>
    </div>
    <p class="xs muted" style="margin:0;text-align:right">No computador: teclas A–E selecionam · Enter confirma/avança${!quiz.instant ? ' · ←/→ navegam' : ''}</p>
    <div class="card">
      <div class="chip-row"><span class="chip chip-line">${esc(quiz.title)}</span><span class="chip">${total} questões</span></div>
      <div class="progress-track mt-12"><div class="progress-fill" style="width:${Math.round(100 * (idx + 1) / total)}%"></div></div>
      <div class="progress-meta"><span>Questão ${idx + 1} de ${total} · ${answeredCount} respondida(s)</span><span id="quiz-timer">${formatTime(Math.round((Date.now() - quiz.startedAt) / 1000))}</span></div>
      <div class="q-dots mt-8">${dots}</div>
      ${quiz.scopeNote ? `<p class="xs muted mt-12">${esc(quiz.scopeNote)}</p>` : ''}
    </div>
    <div class="card">
      <div class="chip-row mb-8"><span class="chip chip-line">${discEmoji(q.disciplina)} ${esc(q.disciplina)}</span><span class="chip chip-line">${esc(q.assunto)}</span>${q.origem === 'autoral' ? `<span class="chip chip-accent">Autoral (não oficial)</span>` : ''}${letters.length < 5 ? `<span class="chip chip-warn">${letters.length} alternativas — prova análoga (PCTO usa A–E)</span>` : ''}</div>
      <div class="question-text">${esc(q.enunciado)}</div>
      <div class="options">${opts}</div>
      <div class="mt-12">${feedback}</div>
    </div>
    ${quiz.skippedMissing > 0 ? `<div class="why-box">Observação: o banco oficial tinha menos questões do que o planejado (${quiz.skippedMissing} a menos). Não há questões fictícias neste app.</div>` : ''}
    ${nav}
    ${!quiz.instant ? `<div class="why-box">No simulado não há correção imediata. Ao finalizar, todas as respostas são registradas e as erradas vão para a revisão espaçada.</div>` : ''}
  </div>`;
}

// ======================= QUESTÕES TAB =======================
function renderQuestoesTab() {
  const p = getProgress(state, DATA, todayISO());
  const discRows = Object.entries(DATA.disc).map(([nome, d]) => {
    const bank = d.banco_questoes;
    const stat = p.byDisc && null; // stats por questão calculada abaixo
    let attempts = 0, correct = 0;
    for (const [qid, list] of Object.entries(state.tentativas)) {
      const q = DATA.qById.get(qid);
      if (q?.disciplina === nome) { attempts += list.length; correct += list.filter(a => a.correta).length; }
    }
    const acc = attempts ? Math.round(100 * correct / attempts) : null;
    return `<div class="list-item">
      <div class="grow"><div class="strong small">${discEmoji(nome)} ${esc(nome)}</div><div class="xs muted">${bank} questão(ões) no banco · ${attempts ? `${acc}% de acerto (${attempts})` : 'ainda não respondida'}</div></div>
      <span class="chip ${bank >= 5 ? 'chip-ok' : bank > 0 ? 'chip-warn' : 'chip-line'}">${bank}</span>
    </div>`;
  }).join('');
  const discOptions = Object.entries(DATA.disc).filter(([, d]) => d.banco_questoes > 0).map(([nome, d]) => `<option value="${esc(nome)}">${esc(nome)} (${d.banco_questoes})</option>`).join('');
  const totalQ = DATA.questoes.meta.total;
  const oficiaisQ = DATA.questoes.questoes.filter(q => q.origem !== 'autoral').length;
  const autoraisQ = totalQ - oficiaisQ;
  const diag = state.diagnostico;
  return `${topbar('Questões')}
    <div class="card">
      <div class="eyebrow">Banco de questões · ${totalQ} questões</div>
      <h2 class="mt-8">Questões para treinar</h2>
      <p class="small muted mt-8"><strong>${oficiaisQ} questões oficiais do Cebraspe</strong> (81 A–E da PC-MA 2026 — Oficial Investigador + 27 A–E da PC-CE 2025 — Delegado, conteúdo compatível + 19 A–D da CBM-TO 2022 + 4 A–D da CBM-TO 2021 + 1 A–E da PC-MA 2026 — Delegado, Marco Civil) + <strong>${autoraisQ} questões autorais identificadas</strong>, com gabarito comentado, para reforçar Legislação Especial, Estatística e Informática. As autorais <strong>não</strong> são questões oficiais. As questões A–D são reforço de conteúdo — o PCTO usa 5 alternativas A–E. Nenhuma questão foi criada por IA.</p>
      <div class="stat-grid mt-16">
        <div class="stat"><small>Respondidas</small><strong>${p.questions}</strong></div>
        <div class="stat"><small>Acerto geral</small><strong>${p.questions ? Math.round(p.accuracy * 100) + '%' : '—'}</strong></div>
        <div class="stat"><small>Erros em aberto</small><strong>${Object.values(state.erros).filter(e => !e.resolvido).length}</strong></div>
        <div class="stat"><small>Revisões hoje</small><strong>${p.dueReviews}</strong></div>
      </div>
    </div>
    <div class="card">
      <div class="eyebrow">Ponto de partida</div>
      <h3 class="mt-8">Diagnóstico inicial — 20 questões</h3>
      <p class="small muted mt-8">20 questões oficiais A–E sorteadas pelos pesos do edital para medir seu ponto de partida por disciplina. O resultado alimenta os alertas e o reforço adaptativo do app.</p>
      ${diag ? `<div class="why-box mt-12"><strong>Último diagnóstico (${formatDateShort(diag.data)}):</strong> ${diag.correct}/${diag.total} (${Math.round(100 * diag.correct / diag.total)}%) · ${Object.entries(diag.byDisc).map(([d, v]) => `${esc(d)} ${v.correct}/${v.total}`).join(' · ')}</div>` : ''}
      <div class="btn-row mt-12"><button class="btn btn-secondary" data-action="start-diagnostico">${diag ? 'Refazer diagnóstico (20 questões)' : 'Fazer diagnóstico inicial'}</button></div>
    </div>
    <div class="section-title"><h2>Praticar</h2></div>
    <div class="card">
      <div class="field"><label for="free-disc">Disciplina</label><select class="select" id="free-disc">${discOptions}</select></div>
      <div class="field"><label for="free-count">Quantidade de questões</label><select class="select" id="free-count"><option value="5">5 questões</option><option value="10" selected>10 questões</option><option value="20">20 questões</option></select></div>
      <button class="btn btn-block" data-action="start-free-quiz">Começar prática</button>
    </div>
    <div class="card">
      <h3>Simulado</h3>
      <p class="small muted mt-8">Sem correção imediata. Escolha se quer um simulado geral (pesos do edital, como na prova) ou focado nas disciplinas que você já estudou.</p>
      ${(() => { const est = [...studiedDisciplines(state)]; return est.length ? `<p class="xs muted mt-8">Disciplinas estudadas até agora: ${est.length} — ${est.map(esc).join(', ')}.</p>` : `<p class="xs muted mt-8">Você ainda não concluiu teoria de nenhuma disciplina.</p>`; })()}
      <div class="field mt-12"><label for="sim-count">Tamanho</label><select class="select" id="sim-count"><option value="10">10 questões</option><option value="20" selected>20 questões</option><option value="40">40 questões</option><option value="80">80 questões (quando o banco permitir)</option></select></div>
      <div class="field"><label for="sim-escopo">Escopo</label><select class="select" id="sim-escopo"><option value="geral">Geral — pesos do edital (como na prova)</option><option value="estudadas">Somente disciplinas já estudadas</option></select></div>
      <button class="btn btn-secondary btn-block" data-action="start-simulado">Iniciar simulado</button>
    </div>
    <div class="section-title"><h2>Cobertura do banco</h2><span class="small muted">por disciplina</span></div>
    <div class="list">${discRows}</div>
    <div class="why-box mt-12"><strong>Cobertura atual:</strong> Penal (27), Processo Penal (14), Constitucional (12), Administrativo (10), Língua Portuguesa (20), Informática (21), Matemática/RL (10), Estatística (10), Legislação Especial (12), História/TO (9), Contabilidade (6) e Direitos Humanos (5). Onde o banco oficial é curto (Estatística e Legislação Especial), há questões autorais identificadas com comentário; nos simulados gerais, o app prioriza questões oficiais A–E. Se usar questões de plataforma, registre a origem.</div>`;
}

// ======================= REVISÃO =======================
function renderReview() {
  const date = todayISO();
  const due = getDueReviews(state, date);
  const upcoming = state.revisoes.filter(r => r.status === 'pendente' && r.devidaEm > date).sort((a, b) => a.devidaEm.localeCompare(b.devidaEm)).slice(0, 6);
  const erros = Object.entries(state.erros).filter(([, e]) => !e.resolvido).map(([qid, e]) => ({ qid, e, q: DATA.qById.get(qid) })).filter(x => x.q);
  let html = `${topbar('Revisão')}
    <div class="card">
      <div class="eyebrow">Recuperação ativa + revisão espaçada</div>
      <h2 class="mt-8">${due.length ? `${due.length} revisão(ões) para hoje` : 'Tudo em dia por aqui'}</h2>
      <p class="small muted mt-8">Itens concluídos em teoria e questões erradas reaparecem em D1, D3, D7, D14 e D30. Avalie com honestidade: "difícil" volta amanhã; "fácil" espaça mais.</p>
      ${due.length ? '' : `<div class="empty-state"><span class="big-emoji">🌤️</span><p class="muted">Nenhuma revisão vencida agora. Você pode reforçar um erro do caderno abaixo.</p></div>`}
    </div>`;
  if (due.length) {
    html += `<div class="section-title"><h2>Revisar agora</h2><span class="small muted">${due.length} item(ns)</span></div>`;
    html += `<div class="list">` + due.map(r => `
      <article class="card review-card">
        <div class="chip-row"><span class="chip">${r.tipo === 'questao' ? 'Questão errada' : 'Teoria'}</span><span class="chip chip-line">${esc(r.disciplina || '')}</span>${r.etapa ? `<span class="chip chip-line">etapa ${r.etapa}</span>` : ''}</div>
        <div class="review-q">${esc(r.titulo)}</div>
        <p class="small muted">${esc(r.prompt)}</p>
        ${r.tipo === 'topico' && state.resumos?.[r.refId] ? `<details class="resumo-mostrar"><summary class="small">Conferir meu resumo salvo depois de tentar</summary><p class="small muted" style="white-space:pre-wrap;margin-top:8px">${esc(state.resumos[r.refId].texto)}</p></details>` : ''}
        <div class="rating-row">
          <button class="btn btn-danger btn-sm" data-action="rate-review" data-id="${r.id}" data-rating="dificil">Difícil</button>
          <button class="btn btn-secondary btn-sm" data-action="rate-review" data-id="${r.id}" data-rating="ok">Ok</button>
          <button class="btn btn-sm" data-action="rate-review" data-id="${r.id}" data-rating="facil">Fácil</button>
        </div>
      </article>`).join('') + `</div>`;
  }
  if (upcoming.length) {
    html += `<div class="section-title"><h2>Próximas</h2></div><div class="list">` + upcoming.map(r => `<div class="list-item"><div class="grow"><div class="small strong">${esc(r.titulo)}</div><div class="xs muted">${r.tipo === 'questao' ? 'Questão' : 'Teoria'} · ${esc(r.disciplina || '')}</div></div><span class="chip chip-line">${formatDateShort(r.devidaEm)}</span></div>`).join('') + `</div>`;
  }
  if (erros.length) {
    html += `<div class="section-title"><h2>Caderno de erros</h2><span class="small muted">${erros.length} em aberto</span></div><div class="list">` + erros.slice(0, 12).map(({ qid, e, q }) => `
      <div class="list-item" style="align-items:flex-start">
        <div class="grow"><div class="strong small">${esc(q.disciplina)} · Q${q.id.replace('pcma26-', '')}</div><div class="xs muted mt-8">Motivo: ${esc({ conteudo: 'Conteúdo', interpretacao: 'Interpretação', descuido: 'Descuido', chute: 'Chute' }[e.causa] || e.causa)} · Gabarito: ${q.gabarito}</div><div class="xs muted mt-8">${esc(q.enunciado.slice(0, 130))}${q.enunciado.length > 130 ? '…' : ''}</div></div>
        <button class="btn btn-secondary btn-sm" data-action="refazer-erro" data-qid="${qid}">Refazer</button>
      </div>`).join('') + `</div>`;
  } else {
    html += `<div class="card card-soft mt-12"><div class="small muted">Nenhum erro em aberto no caderno. As questões erradas aparecem aqui para você refazer e corrigir a causa.</div></div>`;
  }
  return html;
}

// ======================= REDAÇÃO =======================
const REDACAO_CRITERIOS = [
  { label: 'Atendimento ao tema e aos aspectos', desc: '0 = foge ao tema; 1 = tangencia; 2 = aborda o tema, mas deixa um aspecto de fora; 3 = atende ao tema e aos aspectos, com desenvolvimento parcial; 4 = atende plenamente ao tema e aos dois aspectos do comando.' },
  { label: 'Conteúdo e argumentação', desc: '0 = sem argumentos; 1 = opiniões soltas; 2 = argumentos genéricos ou pouco desenvolvidos; 3 = argumentos claros, com algum repertório; 4 = argumentos consistentes, articulados e ancorados em norma, doutrina, dado ou exemplo pertinente.' },
  { label: 'Estrutura e coesão', desc: '0 = texto sem organização; 1 = ideias desconexas; 2 = estrutura incompleta ou coesão falha; 3 = introdução, desenvolvimento e conclusão reconhecíveis, com conectivos adequados; 4 = progressão clara, parágrafos bem articulados e conclusão coerente com a tese.' },
  { label: 'Norma culta', desc: '0 = incompreensível; 1 = muitos erros graves; 2 = erros frequentes; 3 = poucos desvios; 4 = domínio da norma culta, sem desvios relevantes de ortografia, concordância, regência, pontuação e colocação.' },
  { label: 'Adequação ao limite de linhas', desc: '0 = mais de 15 linhas ou menos de 5; 1 = 5–6 linhas; 2 = 7–9 linhas; 3 = 10–11 linhas; 4 = 12–15 linhas, com uso eficiente do espaço.' },
];
const REDACAO_STOP = new Set(('a o e de da do das dos em no na nos nas um uma uns umas para por pelo pela pelos pelas com sem sob sobre entre que se como ao aos à às seu sua seus suas este esta estes estas esse essa esses essas isso aquilo ele ela eles elas nao mais muito pouco todo toda todos todas ja foi ser sao estar esta estao ter tem ha havia ou mas porem contudo entretanto tambem apenas cada qual quando onde porque pois assim mesmo ainda depois antes ate apos sem numerico').normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/\s+/));
const REDACAO_STOP_TEMA = new Set([...REDACAO_STOP, ...('redija texto dissertativo argumentativo sobre tema Aborde necessariamente aspectos linhas limite portugues escrito norma culta apresente fundamentacao pertinente').normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/\s+/)]);
const REDACAO_CONECTIVOS = {
  'adição': ['alem disso', 'outrossim', 'ademais', 'tambem', 'nao so'],
  'oposição': ['porem', 'contudo', 'entretanto', 'todavia', 'mas', 'embora', 'ainda que', 'apesar de', 'por outro lado'],
  'causa': ['porque', 'pois', 'uma vez que', 'visto que', 'ja que', 'em razao de', 'devido a'],
  'conclusão': ['portanto', 'logo', 'dessa forma', 'por conseguinte', 'em sintese', 'em suma', 'conclui-se', 'diante disso', 'de modo que', 'de forma que', 'por isso'],
  'finalidade': ['a fim de', 'para que', 'com o objetivo de'],
  'condição': ['caso', 'desde que'],
  'explicação': ['com efeito', 'vale dizer', 'na verdade', 'isto e', 'ou seja'],
  'exemplificação': ['por exemplo', 'a saber', 'tais como'],
  'comparação': ['assim como', 'tal como', 'do mesmo modo'],
};

function normTxt(s) {
  return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
}
function tokenizar(s) {
  return (String(s || '').match(/[A-Za-zÀ-ÿ0-9]+/g) || []);
}
function draftTema() {
  return DATA.temas.temas.find(t => t.id === redacaoDraft?.temaId) || { titulo: redacaoDraft?.titulo || '', comando: redacaoDraft?.comando || '' };
}
function contemExpressao(textoNorm, expr) {
  const e = normTxt(expr).trim();
  if (!e) return false;
  return new RegExp(`(^|[^a-z0-9])${e.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^a-z0-9])`).test(textoNorm);
}
function analisarRedacao(texto, tema) {
  const bruto = String(texto || '');
  const linhas = redacaoLines(bruto);
  const norm = normTxt(bruto);
  const tokens = tokenizar(bruto);
  const tokensNorm = tokens.map(normTxt);
  const palavras = tokens.length;
  const frases = bruto.split(/[.!?]+(?:\s|$)/).map(f => f.trim()).filter(Boolean);
  const palavrasPorFrase = frases.map(f => tokenizar(f).length).filter(n => n > 0);
  const longas = palavrasPorFrase.filter(n => n > 32).length;
  const mediaPalavras = palavrasPorFrase.length ? Math.round(palavrasPorFrase.reduce((s, n) => s + n, 0) / palavrasPorFrase.length) : 0;

  // Termos centrais do tema/comando
  const kwMap = new Map();
  for (const w of tokenizar(`${tema?.titulo || ''} ${tema?.comando || ''}`)) {
    const n = normTxt(w);
    if (n.length >= 5 && !REDACAO_STOP_TEMA.has(n) && !/^\d+$/.test(n) && !kwMap.has(n)) kwMap.set(n, w.toLowerCase());
  }
  const kwLista = [...kwMap.entries()].slice(0, 16);
  const tokensSet = new Set(tokensNorm);
  const matched = kwLista.filter(([n]) => tokensSet.has(n) || (n.length >= 7 && norm.includes(n.slice(0, n.length - 2))));
  const pctTema = kwLista.length ? Math.round(100 * matched.length / kwLista.length) : 0;

  // Conectivos por categoria
  const cats = Object.entries(REDACAO_CONECTIVOS).filter(([, lista]) => lista.some(e => contemExpressao(norm, e))).map(([c]) => c);

  // Primeira pessoa, informalidade, clichês e repertório
  const primeiraPessoa = (norm.match(/\b(eu|meu|minha|meus|minhas|nosso|nossa|nossos|nossas|acho|penso|acredito)\b/g) || []);
  const informal = (norm.match(/\b(a gente|pra|pro|ta|to|ne|bacana|beleza|coisa|tipo assim|meio que|um monte de)\b/g) || []);
  const cliches = ['desde os primordios', 'nos dias atuais', 'nos dias de hoje', 'e sabido que', 'todos sabem que', 'vivemos em uma sociedade', 'com o advento', 'na sociedade atual'].filter(e => contemExpressao(norm, e));
  const repertorio = /\b(constituicao|cf|artigo|art|lei|codigo|eca|clt|stf|stj|onu|pacto|convencao|estatuto|doutrina|jurisprudencia)\b/.test(norm) || /\b\d{1,3}\.\d{3}\/\d{4}\b/.test(bruto);

  // Repetições de palavras de conteúdo
  const cont = {};
  for (const n of tokensNorm) if (n.length >= 5 && !REDACAO_STOP.has(n)) cont[n] = (cont[n] || 0) + 1;
  const repetidas = Object.entries(cont).filter(([, c]) => c >= 3).sort((a, b) => b[1] - a[1]).slice(0, 5);

  const diag = [];
  if (!linhas) {
    diag.push({ tipo: 'info', texto: 'Escreva o texto para receber o relatório de correção assistida.' });
  } else {
    if (linhas > 15) diag.push({ tipo: 'bad', texto: `Excede o limite: ${linhas} linhas. Reduza para até 15 antes de salvar.` });
    else if (linhas < 8) diag.push({ tipo: 'warn', texto: `Texto curto (${linhas} linhas). Desenvolva mais o tema — o limite é de até 15 linhas.` });
    else if (linhas < 12) diag.push({ tipo: 'info', texto: `Dentro do limite (${linhas} linhas), mas ainda há espaço para desenvolver melhor (ideal: 12–15).` });
    else diag.push({ tipo: 'ok', texto: `Limite de linhas adequado (${linhas} de 15).` });
    if (linhas === 1) diag.push({ tipo: 'warn', texto: 'Um único bloco: divida em introdução, desenvolvimento e conclusão (3–4 parágrafos).' });
    else if (linhas === 2) diag.push({ tipo: 'info', texto: 'Dois parágrafos: verifique se há introdução, desenvolvimento e conclusão distinguíveis.' });
    else if (linhas >= 3 && linhas <= 4) diag.push({ tipo: 'ok', texto: `${linhas} parágrafos: estrutura adequada para 15 linhas.` });
    else if (linhas >= 6) diag.push({ tipo: 'warn', texto: `${linhas} parágrafos em até 15 linhas podem fragmentar o texto; agrupe ideias.` });

    if (kwLista.length) {
      if (pctTema >= 45 || matched.length >= 4) diag.push({ tipo: 'ok', texto: `Retoma o tema: ${matched.length} de ${kwLista.length} termos centrais encontrados (${matched.slice(0, 6).map(x => x[1]).join(', ')}).` });
      else if (matched.length >= 2) diag.push({ tipo: 'warn', texto: `Retomada parcial do tema: só ${matched.length} de ${kwLista.length} termos centrais (${matched.map(x => x[1]).join(', ')}). Reforce palavras-chave do comando.` });
      else diag.push({ tipo: 'bad', texto: 'O texto quase não retoma os termos centrais do tema/comando. Verifique se respondeu exatamente ao que foi pedido.' });
    }
    if (cats.length >= 3) diag.push({ tipo: 'ok', texto: `Boa articulação: ${cats.length} categorias de conectivos identificadas (${cats.join(', ')}).` });
    else if (cats.length >= 1) diag.push({ tipo: 'warn', texto: `Poucos conectivos (${cats.join(', ')}). Use transições explícitas entre parágrafos e ideias.` });
    else diag.push({ tipo: 'bad', texto: 'Não foram identificados conectivos discursivos. Articule os parágrafos com operadores argumentativos.' });
    if (primeiraPessoa.length) diag.push({ tipo: 'warn', texto: `Possível 1ª pessoa/marca subjetiva ("${[...new Set(primeiraPessoa)].slice(0, 4).join('", "')}"). Prefira impessoalidade e argumentação objetiva.` });
    else diag.push({ tipo: 'ok', texto: 'Não foram encontradas marcas claras de 1ª pessoa.' });
    if (informal.length) diag.push({ tipo: 'warn', texto: `Registro informal/vago: "${[...new Set(informal)].slice(0, 5).join('", "')}". Troque por expressão da norma culta.` });
    else diag.push({ tipo: 'ok', texto: 'Nenhum marcador claro de informalidade foi detectado.' });
    if (cliches.length) diag.push({ tipo: 'warn', texto: `Abertura/lugar-comum: "${cliches[0]}". Prefira começar direto pela tese.` });
    if (longas > 1) diag.push({ tipo: 'warn', texto: `${longas} frases com mais de 32 palavras. Divida períodos longos para ganhar clareza.` });
    else if (palavrasPorFrase.length) diag.push({ tipo: 'ok', texto: `Extensão média das frases: ${mediaPalavras} palavras.` });
    if (repertorio) diag.push({ tipo: 'ok', texto: 'Há referência a norma, jurisprudência ou fonte — bom indício de fundamentação (confira se está correta).' });
    else diag.push({ tipo: 'info', texto: 'Nenhuma referência normativa/jurisprudencial explícita foi detectada. Se o comando pedir fundamentação, ancore em lei, doutrina, dado ou exemplo.' });
    if (repetidas.length && repetidas[0][1] >= 4) diag.push({ tipo: 'warn', texto: `Repetição excessiva: "${repetidas.map(([w, c]) => `${w} (${c}×)`).join(', ')}". Use sinônimos ou retome por pronomes.` });
    else diag.push({ tipo: 'ok', texto: 'Não há repetição excessiva de palavras de conteúdo.' });
  }
  return { linhas, palavras, frases: frases.length, mediaPalavras, longas, keywords: { total: kwLista.length, matched: matched.map(x => x[1]), pct: pctTema }, conectivos: { cats, total: cats.length }, primeiraPessoa, informal, cliches, repetidas, repertorio, diag };
}

function analiseHTML(a) {
  const vazia = !a.linhas;
  return `<div class="redacao-analise" id="redacao-analise">
    <div class="redacao-analise-head">
      <strong>🔎 Correção assistida</strong>
      <span class="chip chip-line" style="font-size:.68rem">apoio — não é nota oficial</span>
    </div>
    <div class="diag-stats">
      <span class="diag-stat"><b>${a.linhas}</b> linha(s)</span>
      <span class="diag-stat"><b>${a.palavras}</b> palavra(s)</span>
      <span class="diag-stat"><b>${a.frases}</b> frase(s)</span>
      <span class="diag-stat">média <b>${a.mediaPalavras}</b> palavras/frase</span>
      <span class="diag-stat"><b>${a.keywords.matched.length}/${a.keywords.total}</b> termos do tema</span>
      <span class="diag-stat"><b>${a.conectivos.total}</b> categoria(s) de conectivos</span>
    </div>
    ${!vazia && a.keywords.matched.length ? `<p class="xs muted mt-8">Termos do tema encontrados: ${esc(a.keywords.matched.join(', '))}.</p>` : ''}
    <ul class="diag-list mt-8">${a.diag.map(d => `<li class="diag-item ${d.tipo}"><span class="diag-dot"></span><span>${esc(d.texto)}</span></li>`).join('')}</ul>
    <p class="xs muted mt-8">A análise é heurística (conta linhas, palavras, conectivos e marcas linguísticas) e não corrige conteúdo, coerência ou adequação semântica como um examinador humano. Use-a como checklist antes de salvar.</p>
  </div>`;
}

function resumoAnalise(a) {
  const alertas = a.diag.filter(d => d.tipo === 'warn' || d.tipo === 'bad').length;
  return { linhas: a.linhas, palavras: a.palavras, mediaPalavras: a.mediaPalavras, keywords: a.keywords.matched.length, keywordsTotal: a.keywords.total, conectivos: a.conectivos.total, alertas };
}

function atualizarPreviewRedacao() {
  if (!redacaoDraft) return;
  const d = redacaoDraft;
  const lines = redacaoLines(d.texto);
  const nc = d.criterios.reduce((s, v) => s + Number(v || 0), 0);
  const npd = calcNPD(nc, d.ne, lines);
  const counter = document.getElementById('line-counter');
  if (counter) {
    counter.classList.toggle('over', lines > 15);
    counter.innerHTML = `<span>${lines} linha(s) escritas</span><span>Limite: 15 linhas</span>`;
  }
  const box = document.getElementById('redacao-npd-box');
  if (box) {
    box.classList.toggle('bad', npd < 10);
    const meta = document.getElementById('redacao-npd-meta');
    if (meta) meta.textContent = `NC estimado: ${nc}/20 · TL: ${lines} · NE: ${d.ne}`;
    const score = document.getElementById('redacao-npd-score');
    if (score) score.textContent = npd.toFixed(2);
    const hint = document.getElementById('redacao-npd-hint');
    if (hint) hint.textContent = lines === 0 ? 'Escreva o texto para calcular.' : lines > 15 ? 'Acima de 15 linhas: reduza antes de salvar.' : npd >= 10 ? 'Acima do mínimo de 10,00.' : 'Abaixo do mínimo de 10,00 — reescreva e reduza os erros.';
  }
  const alvo = document.getElementById('redacao-analise');
  if (alvo) alvo.outerHTML = analiseHTML(analisarRedacao(d.texto, draftTema()));
}

function initRedacaoDraft(act = null) {
  const temas = DATA.temas.temas;
  let tema = act?.tema_id ? temas.find(t => t.id === act.tema_id) : null;
  if (!tema) {
    const seed = act ? [...act.id].reduce((s, c) => s + c.charCodeAt(0), 0) : Math.floor(Math.random() * temas.length);
    tema = temas[seed % temas.length];
  }
  redacaoDraft = {
    activityId: act?.id || null, temaId: tema.id, titulo: tema.titulo, comando: tema.comando, fonte: tema.fonte,
    texto: '', ne: 0, criterios: [2, 2, 2, 2, 2],
  };
  redacaoResultado = null;
}

function redacaoLines(text) {
  if (!text || !text.trim()) return 0;
  return text.split(/\r?\n/).filter(l => l.trim().length > 0).length;
}

function redacaoFormHTML(act = null) {
  if (!redacaoDraft || (redacaoDraft.activityId || null) !== (act?.id || null)) initRedacaoDraft(act);
  const d = redacaoDraft;
  const temas = DATA.temas.temas;
  const lines = redacaoLines(d.texto);
  const nc = d.criterios.reduce((s, v) => s + Number(v || 0), 0);
  const npdPrev = calcNPD(nc, d.ne, lines);
  const critLabels = REDACAO_CRITERIOS.map(c => c.label);
  const analise = analisarRedacao(d.texto, { titulo: d.titulo, comando: d.comando });
  let html = `${act ? `<button class="back-btn" data-action="complete-redacao-exit">${icon('back')} Voltar para Hoje</button>` : topbar('Redação')}
    <div class="card">
      <div class="chip-row"><span class="chip chip-warn">Redação</span><span class="chip chip-line">até 15 linhas</span><span class="chip chip-line">20 pontos</span><span class="chip chip-line">mínimo 10,00</span></div>
      <h2 class="mt-12">${act ? esc(act.titulo) : 'Treino de redação'}</h2>
      <p class="small muted mt-8"><strong>Tema:</strong> ${esc(d.titulo)}</p>
      <p class="small muted mt-8">${esc(d.comando)}</p>
      <p class="xs muted mt-8">${esc(d.fonte || 'Tema de treino')}</p>
      ${!act ? `<div class="field mt-12"><label for="tema-select">Trocar tema</label><select class="select" id="tema-select">${temas.map(t => `<option value="${t.id}" ${t.id === d.temaId ? 'selected' : ''}>${esc(t.titulo)}</option>`).join('')}</select></div>` : ''}
      <div class="divider"></div>
      <div class="field"><label for="redacao-texto">Seu texto (uma linha da redação por linha do campo — até 15)</label>
        <textarea class="textarea" id="redacao-texto" data-input="redacao-texto" placeholder="Digite uma linha da redação por linha do campo, até 15 linhas. Parágrafos podem começar em linhas diferentes...">${esc(d.texto)}</textarea>
        <div class="line-counter ${lines > 15 ? 'over' : ''}" id="line-counter"><span>${lines} linha(s) escritas</span><span>Limite: 15 linhas</span></div>
      </div>
      ${analiseHTML(analise)}
      <div class="divider"></div>
      <h3>Autoavaliação por rubrica (0–4 cada)</h3>
      <p class="xs muted mt-8">A nota final do PCTO é NPD = NC − (4×NE÷TL). A rubrica é uma estimativa de estudo, não uma correção oficial. Selecione a nota com honestidade; o guia abaixo descreve cada nível.</p>
      <div class="mt-8">
        ${critLabels.map((l, i) => `<div class="rubric-row"><span>${l}</span><select data-redacao-crit="${i}" aria-label="${l}">${[0, 1, 2, 3, 4].map(v => `<option value="${v}" ${Number(d.criterios[i]) === v ? 'selected' : ''}>${v}</option>`).join('')}</select></div>`).join('')}
      </div>
      <details class="accordion rubric-guide">
        <summary>Guia da rubrica — o que observar em cada critério (0–4)</summary>
        <div class="accordion-body">
          <ul class="resumo-list">${REDACAO_CRITERIOS.map(c => `<li><strong>${esc(c.label)}:</strong> ${esc(c.desc)}</li>`).join('')}</ul>
          <p class="xs muted mt-8">O critério "Adequação ao limite de linhas" deve acompanhar o contador: 12–15 linhas = 4; 10–11 = 3; 7–9 = 2; 5–6 = 1; menos de 5 ou mais de 15 = 0.</p>
        </div>
      </details>
      <div class="field mt-12"><label for="redacao-ne">Erros de modalidade escrita (NE)</label><input class="input" id="redacao-ne" type="number" min="0" max="100" value="${d.ne}" data-input="redacao-ne" /><span class="xs muted">Conte cada desvio de ortografia, acentuação, concordância, regência, pontuação ou colocação. Na correção oficial, o NE é descontado na fórmula do NPD.</span></div>
      <div class="result-box ${npdPrev < 10 ? 'bad' : ''}" id="redacao-npd-box">
        <div class="progress-meta"><span id="redacao-npd-meta">NC estimado: ${nc}/20 · TL: ${lines} · NE: ${d.ne}</span><span>NPD estimado</span></div>
        <div class="score" id="redacao-npd-score">${npdPrev.toFixed(2)}</div>
        <div class="xs muted mt-8" id="redacao-npd-hint">${lines === 0 ? 'Escreva o texto para calcular.' : lines > 15 ? 'Acima de 15 linhas: reduza antes de salvar.' : npdPrev >= 10 ? 'Acima do mínimo de 10,00.' : 'Abaixo do mínimo de 10,00 — reescreva e reduza os erros.'}</div>
      </div>
      <p class="xs muted mt-8">A correção assistida e o NPD estimado são ferramentas de estudo. A avaliação oficial é feita por examinadores do Cebraspe, com base nos critérios do edital e no padrão de resposta.</p>
      <div class="btn-row mt-16">
        <button class="btn" data-action="save-redacao">${icon('check')} Salvar redação</button>
        ${act ? '' : `<button class="btn btn-secondary" data-action="new-redacao">Novo tema</button>`}
      </div>
    </div>`;
  return html;
}

function redacaoHTML(act = null) {
  let html = redacaoFormHTML(act);
  if (redacaoResultado) {
    html += `<div class="card card-soft mt-12" style="border-color:#c6dcd9;background:var(--brand-soft)">
      <div class="eyebrow">Redação salva</div>
      <div class="score" style="font-size:1.6rem;font-weight:800">NPD estimado: ${redacaoResultado.npd.toFixed(2)}</div>
      <p class="small muted mt-8">${redacaoResultado.linhas} linha(s) · ${redacaoResultado.palavras || 0} palavra(s) · NC ${redacaoResultado.nc}/20 · NE ${redacaoResultado.ne}${redacaoResultado.npd < 10 ? ' · abaixo do mínimo: reescreva a mesma redação reduzindo os erros.' : ''}</p>
      ${redacaoResultado.analise ? `<p class="xs muted mt-8">Correção assistida: ${redacaoResultado.analise.palavras} palavras · ${redacaoResultado.analise.keywords}/${redacaoResultado.analise.keywordsTotal} termos do tema · ${redacaoResultado.analise.conectivos} categoria(s) de conectivos · ${redacaoResultado.analise.alertas} alerta(s) para revisar.</p>` : ''}
      <div class="btn-row mt-12"><button class="btn btn-secondary" data-action="copy-redacao">Copiar texto + relatório</button>${redacaoResultado.activityId ? `<button class="btn btn-secondary" data-action="complete-redacao-exit">Voltar para Hoje</button>` : `<button class="btn btn-secondary" data-action="new-redacao">Escrever outra</button>`}</div>
    </div>`;
  }
  if (!act) {
    const list = state.redacoes.slice().reverse().slice(0, 8);
    html += `<div class="section-title"><h2>Histórico</h2><span class="small muted">${state.redacoes.length} redação(ões)</span></div>`;
    if (list.length) {
      html += `<div class="list">` + list.map(r => `<div class="list-item"><div class="grow"><div class="small strong">${esc(r.titulo)}</div><div class="xs muted">${formatDateShort(r.data)} · ${r.linhas} linha(s) · NC ${r.nc} · NE ${r.ne}</div></div><span class="chip ${r.npd >= 10 ? 'chip-ok' : 'chip-danger'}">${Number(r.npd).toFixed(2)}</span></div>`).join('') + `</div>`;
    } else {
      html += `<div class="card card-soft"><div class="small muted">Nenhuma redação registrada ainda. Use o editor acima para o primeiro treino.</div></div>`;
    }
    html += `<div class="why-box mt-12"><strong>Regra do edital:</strong> redação de até 15 linhas, 20 pontos; NPD = NC − (4×NE÷TL); mínimo 10,00 para aprovação. A avaliação oficial é feita por examinadores do Cebraspe; a rubrica e a correção assistida acima são ferramentas de estudo, não uma nota oficial. Para uma correção humana, use "Copiar texto + relatório" e envie a um professor ou colega.</div>`;
  }
  return html;
}

function saveRedacao() {
  if (!redacaoDraft) return;
  const text = redacaoDraft.texto || '';
  const linhas = redacaoLines(text);
  if (!text.trim()) { toast('Escreva o texto antes de salvar.'); return; }
  if (linhas > 15) { toast('O texto excede 15 linhas. Reduza antes de salvar.'); return; }
  const nc = redacaoDraft.criterios.reduce((s, v) => s + Number(v || 0), 0);
  const ne = Math.max(0, Number(redacaoDraft.ne || 0));
  const npd = calcNPD(nc, ne, linhas);
  const analise = resumoAnalise(analisarRedacao(text, { titulo: redacaoDraft.titulo, comando: redacaoDraft.comando }));
  const rec = { id: `red-${Date.now()}`, activityId: redacaoDraft.activityId, data: todayISO(), temaId: redacaoDraft.temaId, titulo: redacaoDraft.titulo, texto: text, linhas, palavras: analise.palavras, nc, ne, npd, criterios: [...redacaoDraft.criterios], analise };
  state.redacoes.push(rec);
  if (redacaoDraft.activityId) {
    const act = findActivityAnyDay(redacaoDraft.activityId);
    if (act && state.atividades[act.id]?.status !== 'concluida') completeActivity(state, DATA, act, { tempoSeg: 0, nota: npd });
  }
  save();
  redacaoResultado = rec;
  toast('Redação salva. NPD estimado: ' + npd.toFixed(2));
  if (redacaoDraft.activityId) {
    // permanece na tela com resultado e botão de voltar
    render();
  } else {
    initRedacaoDraft(null);
    redacaoResultado = rec;
    render();
  }
}

// ======================= TAF =======================
const TAF_TARGETS = {
  flexao: { label: 'Flexão de braços (1 min)', m: 25, f: 20, unit: 'repetições', maior: true, dica: '4 apoios (masc.) / 6 apoios (fem.)' },
  abdominal: { label: 'Flexão abdominal (1 min)', m: 35, f: 28, unit: 'repetições', maior: true, dica: 'Colchonete; cotovelos além da linha dos joelhos' },
  shuttle: { label: 'Shuttle run (9,14 m)', m: 12, f: 14, unit: 'segundos', maior: false, dica: 'Menor tempo é melhor' },
  corrida: { label: 'Corrida de 12 min', m: 2200, f: 1800, unit: 'metros', maior: true, dica: 'Tentativa única' },
};
function latestTaf() { return state.taf.length ? state.taf[state.taf.length - 1] : null; }
function tafProgress(field, value) {
  const t = TAF_TARGETS[field]; const sexo = state.perfil.sexo;
  if (!value || !sexo) return null;
  const alvo = sexo === 'f' ? t.f : t.m;
  return t.maior ? value / alvo : alvo / value;
}

function tafRunInfo(week) {
  const w = week?.semana || 1;
  const runMin = w <= 5 ? 30 : 35;
  let detail;
  if (w <= 4) detail = 'trote leve de 15–20 min';
  else if (w <= 9) detail = 'trote contínuo de 20–25 min';
  else if (w <= 14) detail = '8–10 min em ritmo mais forte ou tiros curtos';
  else detail = 'teste/simulação de ritmo (12 min fortes ou 2.200/1.800 m)';
  return { runMin, detail };
}
function tafRoutine(week) {
  const { runMin, detail } = tafRunInfo(week);
  return [
    'Todos os dias, inclusive domingo (5–8 min): flexões (4 ou 6 apoios, conforme seu plano) + abdominais, em séries leves.',
    `1x por semana (quarta, ${runMin} min): aquecimento + ${detail} + volta à calma. É a sua única corrida da semana.`,
  ];
}

function renderTaf() {
  const latest = latestTaf();
  const week = getWeek(DATA, todayISO());
  const sexo = state.perfil.sexo;
  const cards = Object.entries(TAF_TARGETS).map(([k, t]) => {
    const mine = latest ? latest[k] : null;
    const pct = tafProgress(k, mine);
    return `<div class="target-card">
      <small>${t.label}</small>
      <strong>${t.m}/${t.f} <span class="xs muted">${t.unit === 'segundos' ? 's' : t.unit === 'metros' ? 'm' : 'rep'}</span></strong>
      <div class="mine">${mine ? `Seu último: ${mine} ${t.unit === 'segundos' ? 's' : t.unit === 'metros' ? 'm' : 'rep'}${pct ? ` (${Math.round(Math.min(1.2, pct) * 100)}% do alvo)` : ''}` : 'Sem registro'}</div>
      ${pct ? `<div class="bar-track" style="margin-top:6px"><div class="bar-fill" style="width:${Math.min(100, Math.round(pct * 100))}%"></div></div>` : ''}
    </div>`;
  }).join('');
  return `${topbar('TAF')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <div class="eyebrow">Teste de Aptidão Física · eliminatório</div>
      <h2 class="mt-8">Índices e evolução</h2>
      <p class="small muted mt-8">Alvos do edital (item 11): masculino / feminino. ${sexo ? `Comparando com os índices de <strong>${sexo === 'f' ? 'feminino' : 'masculino'}</strong>.` : 'Defina seu sexo em Ajustes ou abaixo para comparar o progresso (usado apenas para os índices do TAF).'}</p>
      <div class="field mt-12" style="max-width:260px"><label for="taf-sexo">Índices de referência</label>
        <select class="select" id="taf-sexo" data-change="set-sexo"><option value="">Selecionar…</option><option value="m" ${sexo === 'm' ? 'selected' : ''}>Masculino</option><option value="f" ${sexo === 'f' ? 'selected' : ''}>Feminino</option></select></div>
      <div class="target-grid mt-12">${cards}</div>
      <div class="why-box mt-12"><strong>Regras críticas:</strong> flexão, abdominal e shuttle têm 2ª tentativa (mínimo 5 min após); a corrida de 12 min tem tentativa única. Há exame toxicológico após os testes. Atestado médico do Anexo IV, válido por 15 dias, é obrigatório no dia.</div>
    </div>
    <div class="card">
      <h3>Sua rotina de treino</h3>
      <p class="small muted mt-8">${week ? `Semana ${week.semana} · ${esc(week.fase)}` : 'Fora do período do plano'}</p>
      <div class="list mt-12">
        <div class="list-item"><div class="grow"><div class="small strong">💪 Flexões e abdominais</div><div class="xs muted">${esc(tafRoutine(week)[0])}</div></div></div>
        <div class="list-item"><div class="grow"><div class="small strong">🏃 Corrida — 1x por semana</div><div class="xs muted">${esc(tafRoutine(week)[1])}</div></div></div>
      </div>
      <p class="xs muted mt-12">Faça aquecimento antes e pare se sentir dor ou tontura. O treino é educacional e não substitui avaliação médica/profissional.</p>
    </div>
    <div class="card">
      <h3>Registrar resultado</h3>
      <div class="field mt-12"><label for="taf-flexao">Flexão de braços (repetições)</label><input class="input" id="taf-flexao" type="number" min="0" inputmode="numeric" value="${tafDraft.flexao ?? ''}" data-input="taf-flexao" /></div>
      <div class="field"><label for="taf-abdominal">Flexão abdominal (repetições)</label><input class="input" id="taf-abdominal" type="number" min="0" inputmode="numeric" value="${tafDraft.abdominal ?? ''}" data-input="taf-abdominal" /></div>
      <div class="field"><label for="taf-shuttle">Shuttle run (segundos)</label><input class="input" id="taf-shuttle" type="number" min="0" step="0.01" inputmode="decimal" value="${tafDraft.shuttle ?? ''}" data-input="taf-shuttle" /></div>
      <div class="field"><label for="taf-corrida">Corrida de 12 min (metros)</label><input class="input" id="taf-corrida" type="number" min="0" inputmode="numeric" value="${tafDraft.corrida ?? ''}" data-input="taf-corrida" /></div>
      <div class="field"><label for="taf-obs">Observação (opcional)</label><input class="input" id="taf-obs" value="${esc(tafDraft.obs || '')}" data-input="taf-obs" /></div>
      <button class="btn btn-block" data-action="save-taf">${icon('check')} Salvar registro</button>
    </div>
    <div class="section-title"><h2>Histórico</h2><span class="small muted">${state.taf.length} registro(s)</span></div>
    ${state.taf.length ? `<div class="list">${state.taf.slice().reverse().slice(0, 8).map(t => `<div class="list-item"><div class="grow"><div class="small strong">${formatDateShort(t.data)}</div><div class="xs muted">Flexão ${t.flexao ?? '—'} · Abdominal ${t.abdominal ?? '—'} · Shuttle ${t.shuttle ?? '—'}s · Corrida ${t.corrida ?? '—'}m</div></div></div>`).join('')}</div>` : `<div class="card card-soft"><div class="small muted">Nenhum resultado registrado ainda. Registre seus primeiros testes para acompanhar a evolução.</div></div>`}
    <div class="why-box mt-12">Fontes: Edital PCTO, item 11 e Anexo IV (pp. 40–49). Índices: flexão 25/20; abdominal 35/28; shuttle 12/14 s; corrida 2.200/1.800 m. Em caso de dúvida, prevalece o edital.</div>`;
}

function tafActivityHTML(act) {
  getOrCreateSession(act);
  const week = getWeek(DATA, todayISO());
  return `<button class="back-btn" data-action="nav" data-route="today">${icon('back')} Voltar para Hoje</button>
    <div class="card">
      <div class="chip-row">${actChip(act)}<span class="chip chip-line">${formatMinutes(act.minutos)}</span></div>
      <h1 class="mt-12">${esc(act.titulo)}</h1>
      <p class="muted mt-8">${esc(act.descricao || '')}</p>
      <div class="why-box mt-12"><strong>Sua rotina TAF:</strong> flexões e abdominais todos os dias (5–8 min) + corrida apenas 1x por semana, na quarta-feira.</div>
      <div class="mt-16">${timerBarHTML()}</div>
      <div class="divider"></div>
      <div class="target-grid">${Object.entries(TAF_TARGETS).map(([k, t]) => `<div class="target-card"><small>${t.label}</small><strong>${t.m}/${t.f}</strong><div class="mine">${esc(t.dica)}</div></div>`).join('')}</div>
      <p class="xs muted mt-12">Segurança: aquecimento antes; interrompa se sentir dor, tontura ou falta de ar. Este plano é educacional e não substitui avaliação médica.</p>
      <div class="btn-row mt-16">
        <button class="btn" data-action="complete-activity">${icon('check')} Concluir treino</button>
        <button class="btn btn-secondary" data-action="nav-taf-record">Registrar resultado</button>
      </div>
    </div>`;
}

// ======================= EVOLUÇÃO =======================
function renderEvolucao() {
  const p = getProgress(state, DATA, todayISO());
  const studiedMin = state.sessoes.reduce((s, x) => s + (x.tempoSeg || 0), 0) / 60;
  const byDiscAttempts = {};
  for (const [qid, list] of Object.entries(state.tentativas)) {
    const q = DATA.qById.get(qid); if (!q) continue;
    byDiscAttempts[q.disciplina] = byDiscAttempts[q.disciplina] || { n: 0, ok: 0 };
    for (const a of list) { byDiscAttempts[q.disciplina].n++; if (a.correta) byDiscAttempts[q.disciplina].ok++; }
  }
  const discOrder = Object.keys(DATA.disc);
  return `${topbar('Evolução')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <div class="eyebrow">Seu progresso</div>
      <h2 class="mt-8">Até hoje</h2>
      <div class="stat-grid mt-16">
        <div class="stat"><small>Aderência ao plano</small><strong>${Math.round(p.adherence * 100)}%</strong></div>
        <div class="stat"><small>Horas de plano concluídas</small><strong>${(p.doneMin / 60).toFixed(1)}h</strong></div>
        <div class="stat"><small>Questões respondidas</small><strong>${p.questions}</strong></div>
        <div class="stat"><small>Acerto geral</small><strong>${p.questions ? Math.round(p.accuracy * 100) + '%' : '—'}</strong></div>
        <div class="stat"><small>Redações</small><strong>${p.redacoes}</strong></div>
        <div class="stat"><small>Melhor NPD</small><strong>${p.redacoes ? p.bestNPD.toFixed(2) : '—'}</strong></div>
        <div class="stat"><small>Sequência de dias</small><strong>${p.streak}</strong></div>
        <div class="stat"><small>Tempo com atividades abertas</small><strong>${(studiedMin / 60).toFixed(1)}h</strong></div>
      </div>
    </div>
    ${state.diagnostico ? `<div class="card card-soft mt-12"><div class="eyebrow">Diagnóstico inicial · ${formatDateShort(state.diagnostico.data)}</div><p class="small mt-8"><strong>${state.diagnostico.correct}/${state.diagnostico.total} (${Math.round(100 * state.diagnostico.correct / state.diagnostico.total)}%)</strong> — ${Object.entries(state.diagnostico.byDisc).map(([d, v]) => `${esc(d)} ${v.correct}/${v.total}`).join(' · ')}</p><p class="xs muted mt-8">Use este retrato para acompanhar a evolução; refaça o diagnóstico em 3–4 semanas.</p></div>` : ''}
    <div class="section-title"><h2>Tempo concluído por disciplina</h2></div>
    <div class="card">
      ${discOrder.map(d => { const v = p.byDisc[d] || { done: 0, planned: 0 }; const pct = v.planned ? Math.round(100 * v.done / v.planned) : 0; return `<div class="bar-row"><div class="bar-label"><span>${discEmoji(d)} ${esc(d)}</span><span>${(v.done / 60).toFixed(1)}h / ${(v.planned / 60).toFixed(1)}h</span></div><div class="bar-track"><div class="bar-fill" style="width:${Math.min(100, pct)}%"></div></div></div>`; }).join('')}
    </div>
    <div class="section-title"><h2>Acerto em questões por disciplina</h2></div>
    <div class="card">
      ${discOrder.map(d => { const s = byDiscAttempts[d]; if (!s) return `<div class="bar-row"><div class="bar-label"><span>${discEmoji(d)} ${esc(d)}</span><span class="muted">sem tentativas</span></div><div class="bar-track"><div class="bar-fill" style="width:0%"></div></div></div>`; return `<div class="bar-row"><div class="bar-label"><span>${discEmoji(d)} ${esc(d)}</span><span>${Math.round(100 * s.ok / s.n)}% (${s.ok}/${s.n})</span></div><div class="bar-track"><div class="bar-fill" style="width:${Math.round(100 * s.ok / s.n)}%"></div></div></div>`; }).join('')}
    </div>
    <div class="why-box mt-12"><strong>Como usar:</strong> estes números são de estudo, não de aprovação. Se a aderência ficar abaixo de 70% por duas semanas ou o acerto abaixo de 50% em disciplina P1/P2, reduza metas e reforce revisão/teoria (ver Documento 6).</div>`;
}

// ======================= AVISOS =======================
function renderAvisos() {
  const list = DATA.avisos.avisos.map(a => ({ ...a, status: state.avisosStatus[a.id] || a.status }));
  const pend = list.filter(a => a.status === 'pendente').length;
  return `${topbar('Avisos oficiais')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <div class="eyebrow">Monitoramento de fontes oficiais</div>
      <h2 class="mt-8">Editais e prazos</h2>
      <p class="small muted mt-8">Atualizado em ${formatDateShort(DATA.avisos.atualizado_em)}. Avisos "prováveis" vêm do Anexo I; só viram "confirmados" com edital/comunicado da banca ou DOE-TO. Avisos pendentes exigem sua validação antes de alterar o plano.</p>
      ${pend ? `<div class="chip-row mt-12"><span class="chip chip-accent">${pend} aviso(s) pendente(s) de validação</span></div>` : ''}
    </div>
    <div class="list mt-12">
      ${list.map(a => `<article class="card notice ${esc(a.status)}">
        <div class="activity-head"><div><div class="chip-row"><span class="status-pill status-${esc(a.status)}">${esc(a.status)}</span><span class="chip chip-line">${esc(a.tipo || 'aviso')}</span></div><h3 class="mt-8">${esc(a.titulo)}</h3></div></div>
        <p class="small muted mt-8">${esc(a.texto)}</p>
        <p class="xs muted mt-8">Fonte: ${esc(a.fonte)} · ${a.data ? formatDateShort(a.data) : ''} · <a href="${esc(a.url)}" target="_blank" rel="noopener">abrir fonte ${icon('external')}</a></p>
        ${a.status === 'pendente' ? `<div class="btn-row mt-12"><button class="btn btn-sm" data-action="validate-aviso" data-id="${a.id}" data-status="confirmado">Confirmar</button><button class="btn btn-secondary btn-sm" data-action="validate-aviso" data-id="${a.id}" data-status="descartado">Descartar</button></div>` : ''}
      </article>`).join('')}
    </div>
    <div class="why-box mt-12">O monitor local (<code>app/scripts/monitor_oficial.py</code>) consulta a API do Cebraspe e procura novos arquivos/retificações, gravando avisos pendentes neste app. Nada muda no plano sem sua validação.</div>`;
}

// ======================= CONTEÚDO =======================
function renderConteudo() {
  const rows = Object.entries(DATA.disc).sort((a, b) => a[1].ordem - b[1].ordem).map(([nome, d]) => {
    const topics = d.topicos.map(t => `<div class="topic-item"><h4>${esc(t.assunto)} <span class="chip chip-line" style="font-size:.68rem">prof. ${t.profundidade}/3</span></h4><p>${esc(t.subtopicos)}</p><p class="xs muted">Fonte: ${esc(t.fonte)}${t.url ? ` · <a href="${esc(t.url)}" target="_blank" rel="noopener">abrir</a>` : ''}</p><p class="xs" style="margin-top:6px"><button class="link" data-action="open-apostila" data-disc="${esc(nome)}" data-topico="${esc(t.id)}">${icon('book')} Ler a teoria deste tópico na apostila</button></p>${state.resumos?.[t.id] ? `<details class="resumo-mostrar"><summary class="small">Ver meu resumo salvo (${formatDateShort(state.resumos[t.id].data)})</summary><p class="small muted" style="white-space:pre-wrap;margin-top:8px">${esc(state.resumos[t.id].texto)}</p></details>` : ''}</div>`).join('');
    const mats = (d.materiais || []).map(([l, u]) => `<a class="link-pill" href="${esc(u)}" target="_blank" rel="noopener">${esc(l)} ${icon('external')}</a>`).join('');
    return `<details class="accordion">
      <summary><span>${discEmoji(nome)} ${esc(nome)} <span class="chip ${d.prioridade === 'P1' ? 'chip-accent' : d.prioridade === 'P2' ? 'chip-warn' : 'chip-line'}" style="margin-left:6px">${d.prioridade}</span></span><span class="small muted">${d.peso} Q · banco ${d.banco_questoes}</span></summary>
      <div class="accordion-body">
        <p class="small muted">${esc(d.descricao)}</p>
        <div class="btn-row mt-12">${d.banco_questoes > 0 ? `<button class="btn btn-secondary btn-sm" data-action="quick-practice" data-disc="${esc(nome)}">Praticar ${Math.min(5, d.banco_questoes)} questões</button>` : `<span class="chip chip-warn">Sem banco oficial suficiente — foque teoria + resumo ativo</span>`}</div>
        <div class="mt-12">${renderResumoBox(nome, false)}</div>
        <div class="divider"></div>
        ${topics}
        <div class="divider"></div>
        <h3>Materiais verificados</h3>
        <div class="link-list">${mats}</div>
      </div>
    </details>`;
  }).join('');
  return `${topbar('Mapa de conhecimento')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <div class="eyebrow">Conteúdo confirmado no edital</div>
      <h2 class="mt-8">12 disciplinas, 80 questões</h2>
      <p class="small muted mt-8">Tópicos do item 19.2 (pp. 60–63), com prioridade, profundidade, fontes e questões relacionadas. Toque em uma disciplina para ver os assuntos e materiais.</p>
    </div>
    <div class="mt-12">${rows}</div>
    <div class="why-box mt-12">Prioridades P1/P2/P3 derivam do peso oficial e da incidência na prova PC-MA 2026 (Documento 4). "Profundidade" 1 = reconhecer, 2 = compreender/aplicar, 3 = dominar. Cada tópico tem teoria própria na <button class="link" data-action="nav" data-route="apostila">Apostila</button> e fonte oficial verificada na aba <button class="link" data-action="nav" data-route="materiais">Materiais</button>.</div>`;
}

// ======================= APOSTILA =======================
function apostilaStats() {
  const caps = DATA.apostila?.capitulos || [];
  return { caps, total: caps.reduce((s, c) => s + c.secoes.length, 0) };
}

function openApostila(disc, topico) {
  navigate({ name: 'apostila', disc: disc || null, topico: topico || null });
  setTimeout(() => {
    const el = topico ? document.getElementById(`sec-${topico}`) : disc ? document.getElementById(`cap-${DATA.apostila.capitulos.findIndex(c => c.disciplina === disc)}`) : null;
    if (el) el.scrollIntoView({ block: 'start', behavior: 'smooth' });
  }, 80);
}

function renderApostila() {
  const { caps: rawCaps, total } = apostilaStats();
  const caps = rawCaps.slice().sort((a, b) => DATA.disc[a.disciplina].ordem - DATA.disc[b.disciplina].ordem);
  const openDisc = route.disc || null;
  const openTop = route.topico || null;
  const chips = caps.map(c => `<button class="chip chip-line chip-btn" data-action="open-apostila" data-disc="${esc(c.disciplina)}">${discEmoji(c.disciplina)} ${esc(c.disciplina)}</button>`).join('');
  const chapters = caps.map((cap, ci) => {
    const d = DATA.disc[cap.disciplina];
    const hasOpenTop = openTop && cap.secoes.some(s => s.topico_id === openTop);
    const isOpen = openDisc === cap.disciplina || hasOpenTop;
    const sections = cap.secoes.map((s, si) => `<details class="apostila-sec" id="sec-${s.topico_id}" ${s.topico_id === openTop ? 'open' : ''}>
        <summary><span class="apostila-sec-title"><span class="sec-num">${si + 1}</span>${esc(s.titulo)}</span><span class="xs muted">${s.pontos.length} ponto(s)-chave</span></summary>
        <div class="apostila-body">
          <p class="small">${esc(s.texto)}</p>
          ${s.pontos?.length ? `<ul class="resumo-list mt-8">${s.pontos.map(p => `<li>${esc(p)}</li>`).join('')}</ul>` : ''}
          <div class="apostila-foot">
            <span class="xs muted">Fonte oficial: <a href="${esc(s.fonte_url)}" target="_blank" rel="noopener">${esc(s.fonte)} ${icon('external')}</a></span>
            <button class="btn btn-sm btn-secondary" data-action="quick-practice" data-disc="${esc(cap.disciplina)}">Praticar questões</button>
          </div>
        </div>
      </details>`).join('');
    return `<details class="accordion apostila-cap" id="cap-${ci}" ${isOpen ? 'open' : ''}>
      <summary>
        <span>${discEmoji(cap.disciplina)} ${esc(cap.disciplina)} <span class="chip ${d.prioridade === 'P1' ? 'chip-accent' : d.prioridade === 'P2' ? 'chip-warn' : 'chip-line'}" style="margin-left:6px">${d.prioridade}</span><br><span class="xs muted" style="font-weight:500">${esc(d.descricao)}</span></span>
        <span class="small muted" style="white-space:nowrap">${cap.secoes.length} tópicos</span>
      </summary>
      <div class="accordion-body">
        <div class="link-list mt-8">
          <button class="link-pill" data-action="nav" data-route="materiais">${icon('library')} Materiais de ${esc(cap.disciplina)}</button>
          <button class="link-pill" data-action="quick-practice" data-disc="${esc(cap.disciplina)}">${icon('list')} Praticar ${esc(cap.disciplina)}</button>
        </div>
        <div class="apostila-secoes mt-12">${sections}</div>
      </div>
    </details>`;
  }).join('');
  return `${topbar('Apostila')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card card-brand">
      <div class="eyebrow">Teoria própria · tópico a tópico</div>
      <h1 class="mt-8">Apostila PCTO</h1>
      <p class="small mt-8" style="opacity:.92">${caps.length} disciplinas · ${total} tópicos do item 19.2 do edital · pontos-chave e fonte oficial em cada tópico.</p>
    </div>
    <div class="card">
      <h2>Como usar a apostila</h2>
      <p class="small muted mt-8">Cada seção corresponde a <strong>um tópico do edital</strong> e traz: explicação objetiva, pontos-chave para revisar e o link da fonte oficial (lei, edital ou órgão público). Leia primeiro o tópico; depois feche a apostila, escreva um resumo com suas palavras na atividade de teoria e pratique questões.</p>
      <div class="why-box mt-12"><strong>Honestidade intelectual:</strong> este texto é material de apoio elaborado pela equipe (28/12/2026), não é cópia de apostila comercial nem substitui a lei seca. Onde houver divergência, prevalecem o edital e a fonte oficial indicada. Legislação e jurisprudência podem mudar — confira a redação vigente.</div>
      <div class="why-box mt-12"><strong>Atualizações legislativas conferidas em 28/12/2026:</strong> EC 142/2026 (segurança pública: Susp no art. 144-A, fim da Polícia Ferroviária Federal, polícias penais e municipais); Lei 15.358/2026 (Marco Legal do Combate ao Crime Organizado e crimes de domínio social estruturado); Lei 15.245/2025 (alterações na Lei 12.850/2013); Lei 15.410/2026 (tortura contra a mulher no contexto doméstico); Leis 15.383, 15.384 e 15.438/2026 (monitoração eletrônica, violência vicária/vicaricídio e decadência de 12 meses na violência doméstica). Os textos oficiais estão no Planalto e foram checados por script (<code>verificar_apostila.py</code>).</div>
      <div class="chip-row mt-12">${chips}</div>
    </div>
    <div class="section-title"><h2>Disciplinas e tópicos</h2><span class="small muted">toque para abrir</span></div>
    ${chapters}
    <div class="why-box mt-12">Quer treinar depois de ler? Use <button class="link" data-action="nav" data-route="questoes">Questões</button> ou o <button class="link" data-action="nav" data-route="conteudo">Mapa de conteúdo</button>. Para fontes externas (leis, provas e cursos), abra <button class="link" data-action="nav" data-route="materiais">Materiais</button>.</div>`;
}

// ======================= MEU CONCURSO =======================
function renderConcurso() {
  const c = DATA.concurso;
  const h = c.cabecalho;
  const distRows = c.prova_objetiva.distribuicao.map(d => `<tr><td>${esc(d.disciplina)}</td><td>${d.questoes}</td><td>${(d.questoes / 80 * 100).toFixed(2).replace('.', ',')}%</td></tr>`).join('');
  const tafRows = c.taf.map(t => `<tr><td>${esc(t.teste)}</td><td>${esc(t.masculino)}</td><td>${esc(t.feminino)}</td><td>${esc(t.tentativas)}</td></tr>`).join('');
  return `${topbar('Meu concurso')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card card-brand">
      <div class="eyebrow">Foco total neste cargo</div>
      <h1 class="mt-8">${esc(h.cargo)}</h1>
      <p class="small mt-8" style="opacity:.9">${esc(h.orgao)} · Banca: ${esc(h.banca)}</p>
      <div class="chip-row mt-12">
        <span class="chip" style="background:rgba(255,255,255,.16);color:#fff">${h.vagas_totais} vagas</span>
        <span class="chip" style="background:rgba(255,255,255,.16);color:#fff">${esc(h.remuneracao)}</span>
        <span class="chip" style="background:rgba(255,255,255,.16);color:#fff">${esc(h.jornada)}</span>
        <span class="chip" style="background:rgba(255,255,255,.16);color:#fff">Provas: ${esc(h.provas)}</span>
      </div>
    </div>
    <div class="card">
      <div class="eyebrow">Números que importam</div>
      <div class="stat-grid mt-12">
        <div class="stat"><small>Vagas</small><strong>${h.vagas_totais}</strong></div>
        <div class="stat"><small>Inscrição (provável)</small><strong style="font-size:1rem">11/01 a 01/02/2027</strong><small>Taxa ${esc(h.taxa)}</small></div>
        <div class="stat"><small>Provas (provável)</small><strong style="font-size:1.15rem">25/04/2027</strong><small>objetiva + redação</small></div>
        <div class="stat"><small>Curso de formação</small><strong style="font-size:1.15rem">≥ 450 h</strong><small>ESPOL/TO, Palmas</small></div>
      </div>
      <p class="small muted mt-12"><strong>Edital:</strong> ${esc(h.edital)}</p>
      <p class="small muted mt-8"><strong>Locais:</strong> provas objetiva/discursiva em ${esc(h.locais_provas)}; demais etapas ${esc(h.demais_etapas)}.</p>
      <div class="link-list mt-12">
        <a class="link-pill" href="${esc(h.edital_url)}" target="_blank" rel="noopener">Edital oficial (PDF) ${icon('external')}</a>
        <a class="link-pill" href="${esc(h.doe_url)}" target="_blank" rel="noopener">DOE-TO nº 7.206, de 18/12/2026 ${icon('external')}</a>
        <a class="link-pill" href="${esc(h.cebraspe_url)}" target="_blank" rel="noopener">Página do concurso no Cebraspe ${icon('external')}</a>
      </div>
    </div>
    <div class="card">
      <h3>Vagas e reservas</h3>
      <div class="table-wrap mt-8"><table class="info-table"><thead><tr><th>Modalidade</th><th>Vagas</th></tr></thead><tbody>${c.vagas.map(v => `<tr><td>${esc(v.modalidade)}</td><td>${v.vagas}</td></tr>`).join('')}<tr><td><strong>Total</strong></td><td><strong>${h.vagas_totais}</strong></td></tr></tbody></table></div>
      <div class="divider"></div>
      <h3>Requisitos para investidura</h3>
      <ul class="resumo-list mt-8">${c.requisitos.map(r => `<li>${esc(r)}</li>`).join('')}</ul>
    </div>
    <div class="card">
      <h3>Prova objetiva — 80 questões</h3>
      <p class="small muted mt-8">${esc(c.prova_objetiva.formato)}</p>
      <p class="small mt-8"><strong>${esc(c.prova_objetiva.minimo)}</strong></p>
      <p class="small muted mt-8">${esc(c.prova_objetiva.cortes)}</p>
      <div class="table-wrap mt-12"><table class="info-table"><thead><tr><th>Disciplina</th><th>Questões</th><th>Peso</th></tr></thead><tbody>${distRows}<tr><td><strong>Total</strong></td><td><strong>80</strong></td><td><strong>100%</strong></td></tr></tbody></table></div>
    </div>
    <div class="card">
      <h3>Prova discursiva (redação)</h3>
      <p class="small muted mt-8">${esc(c.discursiva.formato)}</p>
      <p class="small mt-8"><strong>Fórmula:</strong> ${esc(c.discursiva.formula)}</p>
      <p class="small mt-8"><strong>${esc(c.discursiva.minimo)}</strong></p>
      <p class="small muted mt-8">${esc(c.discursiva.avaliacao)}</p>
      <button class="btn btn-secondary btn-sm mt-12" data-action="nav" data-route="redacao">Treinar redação agora</button>
    </div>
    <div class="card">
      <h3>TAF — índices mínimos (eliminatório)</h3>
      <div class="table-wrap mt-8"><table class="info-table"><thead><tr><th>Teste</th><th>Masculino</th><th>Feminino</th><th>Tentativas</th></tr></thead><tbody>${tafRows}</tbody></table></div>
      <ul class="resumo-list mt-12">${c.taf_regras.map(r => `<li>${esc(r)}</li>`).join('')}</ul>
      <button class="btn btn-secondary btn-sm mt-12" data-action="nav" data-route="taf">Abrir TAF</button>
    </div>
    <div class="card">
      <h3>Etapas do concurso</h3>
      <ol class="resumo-list mt-8">${c.etapas.map(e => `<li>${esc(e.replace(/^\d+\.\s*/, ''))}</li>`).join('')}</ol>
    </div>
    <div class="card">
      <h3>Cronograma provável (Anexo I)</h3>
      <div class="table-wrap mt-8"><table class="info-table"><thead><tr><th>Data</th><th>Evento</th></tr></thead><tbody>${c.cronograma.map(x => `<tr><td style="white-space:nowrap">${esc(x.data)}</td><td>${esc(x.evento)}</td></tr>`).join('')}</tbody></table></div>
      <p class="xs muted mt-8">Datas prováveis; podem mudar por edital. As fases seguintes serão divulgadas em editais específicos.</p>
      <h3 class="mt-16">Critérios de desempate</h3>
      <ol class="resumo-list mt-8">${c.desempate.map(x => `<li>${esc(x)}</li>`).join('')}</ol>
    </div>
    <div class="why-box"><strong>Não misture os cargos:</strong> ${esc(c.alerta_cargo)}</div>
    <p class="footer-note">${esc(c.meta.aviso)} · Atualizado em ${esc(c.meta.atualizado_em)}</p>`;
}

// ======================= MATERIAIS =======================
function renderMateriais() {
  const mat = DATA.materiais;
  const order = ['Comece por aqui', ...Object.keys(DATA.disc).sort((a, b) => DATA.disc[a].ordem - DATA.disc[b].ordem), 'Questões e plataformas'];
  const byDisc = {};
  for (const r of mat.recursos) { (byDisc[r.disciplina] = byDisc[r.disciplina] || []).push(r); }
  const verif = mat.recursos.filter(r => r.status === 'verificado').length;
  const groups = order.filter(d => byDisc[d]?.length).map(d => {
    const recursos = byDisc[d];
    const emoji = d === 'Comece por aqui' ? '🚀' : d === 'Questões e plataformas' ? '🎯' : discEmoji(d);
    const cards = recursos.map(r => `<div class="list-item material-item" style="align-items:flex-start">
      <div class="grow">
        <div class="chip-row">
          <span class="chip chip-line">${esc(r.tipo)}</span>
          <span class="chip ${r.gratuito === 'Sim' ? 'chip-ok' : 'chip-warn'}">${esc(r.gratuito === 'Sim' ? 'gratuito' : r.gratuito === 'Parcial' ? 'gratuito/pago' : 'pago')}</span>
          ${r.status !== 'verificado' ? `<span class="chip chip-warn">${r.status === 'pendente' ? 'link em validação' : 'acesso manual'}</span>` : ''}
        </div>
        <div class="small strong mt-8">${esc(r.titulo)}</div>
        <div class="xs muted mt-8">${esc(r.descricao)}</div>
        ${r.uso ? `<div class="xs muted mt-8"><strong>Como usar:</strong> ${esc(r.uso)}</div>` : ''}
      </div>
      ${r.url ? `<a class="btn btn-sm btn-secondary" href="${esc(r.url)}" target="_blank" rel="noopener">Abrir ${icon('external')}</a>` : `<span class="chip chip-warn">link pendente</span>`}
    </div>`).join('');
    return `<details class="accordion" ${d === 'Comece por aqui' ? 'open' : ''}>
      <summary><span>${emoji} ${esc(d)}</span><span class="small muted">${recursos.length} material(is)</span></summary>
      <div class="accordion-body"><div class="list">${cards}</div></div>
    </details>`;
  }).join('');
  return `${topbar('Materiais')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <div class="eyebrow">Biblioteca de estudo · verificada em ${esc(mat.meta.atualizado_em)}</div>
      <h2 class="mt-8">Onde estudar cada conteúdo</h2>
      <p class="small muted mt-8">${verif} links verificados (HTTP 200) + ${mat.recursos.length - verif} em validação ou acesso manual. Nenhum link foi inventado; os que falharam estão marcados. O material é de terceiros e não é hospedado pelo app.</p>
      <div class="why-box mt-12">
        <strong>Como usar este app para estudar</strong>
        <ol class="small" style="margin:8px 0 0;padding-left:20px;line-height:1.65">${mat.meta.como_estudar.map(s => `<li>${esc(s)}</li>`).join('')}</ol>
      </div>
      <p class="xs muted mt-12">${esc(mat.meta.aviso)}</p>
    </div>
    <div class="section-title"><h2>Materiais por disciplina</h2><span class="small muted">toque para abrir</span></div>
    ${groups}
    <div class="card card-soft mt-12">
      <h3>Links ainda em validação</h3>
      <div class="list mt-8">${mat.alertas_pendentes.map(a => `<div class="small"><strong>${esc(a.titulo)}:</strong> <span class="muted">${esc(a.texto)}</span></div>`).join('')}</div>
    </div>`;
}

// ======================= CRONOGRAMA =======================
const DIAS_CURTO = ['Dom', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb'];
function diaCurto(iso) { return DIAS_CURTO[new Date(iso + 'T12:00:00').getDay()]; }

function renderCronograma() {
  const today = todayISO();
  const weekNow = getWeek(DATA, today);
  let html = `${topbar('Cronograma')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <div class="eyebrow">17 semanas · 253 h · prova em 25/04/2027 (provável)</div>
      <h2 class="mt-8">Seu cronograma completo</h2>
      <p class="small muted mt-8">Cada semana mostra o foco, o que fazer na redação (tema, tempo e cálculo do NPD), a rotina de TAF (flexões e abdominais todos os dias + uma corrida na quarta) e o plano de cada dia. Toque em uma semana para abrir.</p>
    </div>`;
  html += DATA.plano.semanas.map(s => {
    const isNow = weekNow?.semana === s.semana;
    const reds = [];
    for (const [ds, info] of Object.entries(s.dias)) {
      for (const a of info.atividades) if (a.tipo === 'redacao') reds.push({ ...a, dia: ds });
    }
    const redsHtml = reds.length ? reds.map(a => `<div class="list-item" style="align-items:flex-start">
        <div class="grow">
          <div class="small strong">✍️ ${esc(a.tema_titulo || a.titulo)}</div>
          <div class="xs muted mt-8">${diaCurto(a.dia)} ${formatDateShort(a.dia)} · 35 min · Escreva até 15 linhas, cronometre, autoavalie na rubrica e calcule o NPD (mínimo 10,00).</div>
        </div>
        <button class="btn btn-sm btn-secondary" data-action="open-activity" data-id="${a.id}">Abrir</button>
      </div>`).join('') : `<div class="small muted">Sem redação nesta semana. A partir da semana 2: 1 a 2 redações por semana, com tema, cronômetro de 35 min e cálculo do NPD.</div>`;
    const rotina = tafRoutine(s);
    const daysHtml = Object.entries(s.dias).map(([ds, info]) => `<div class="week-day">
      <strong>${diaCurto(ds)} ${formatDateShort(ds)}</strong>
      <span>${info.atividades.map(a => `${esc(a.titulo)} (${a.minutos}m)`).join(' · ')}</span>
    </div>`).join('');
    return `<details class="accordion" ${isNow ? 'open' : ''}>
      <summary>
        <span>Semana ${s.semana} <span class="small muted" style="font-weight:500">· ${formatDateShort(s.inicio)}–${formatDateShort(s.fim)}</span>${isNow ? ' <span class="chip">agora</span>' : ''}<br><span class="xs muted" style="font-weight:500">${esc(s.fase)}</span></span>
        <span class="small muted">${s.horas}h</span>
      </summary>
      <div class="accordion-body">
        <p class="small"><strong>Foco:</strong> ${esc(s.foco.replace(/;/g, ' · '))}</p>
        <div class="chip-row mt-8"><span class="chip chip-line">${s.meta_questoes} questões na semana</span><span class="chip chip-line">${s.redacao} redação(ões)</span><span class="chip chip-line">TAF: diário + 1 corrida</span></div>
        ${s.marcos?.length ? `<div class="why-box mt-12"><strong>Marco oficial (provável):</strong> ${esc(s.marcos.join(' · '))}</div>` : ''}
        <div class="divider"></div>
        <h3>✍️ Redação da semana — o que fazer</h3>
        <div class="list mt-8">${redsHtml}</div>
        <div class="divider"></div>
        <h3>🏃 TAF da semana</h3>
        <p class="small muted mt-8"><strong>Flexões e abdominais:</strong> ${esc(rotina[0])}</p>
        <p class="small muted mt-8"><strong>Corrida (1x):</strong> ${esc(rotina[1])}</p>
        <div class="divider"></div>
        <h3>Dias da semana</h3>
        <div class="week-days mt-8">${daysHtml}</div>
      </div>
    </details>`;
  }).join('');
  return html + `<div class="why-box mt-12">As datas oficiais do Anexo I são prováveis e podem mudar por edital. A semana 17 (19–25/04) é de revisão leve e logística; a prova está prevista para 25/04/2027. Para estudar a teoria de cada tópico, abra a <button class="link" data-action="nav" data-route="apostila">Apostila</button>.</div>`;
}

// ======================= MAIS =======================
function renderMais() {
  const p = getProgress(state, DATA, todayISO());
  return `${topbar('Mais')}
    <div class="card">
      <div class="eyebrow">Central PCTO</div>
      <h2 class="mt-8">Seu plano em números</h2>
      <div class="chip-row mt-12">
        <span class="chip">17 semanas</span><span class="chip">253 h previstas</span><span class="chip">80 questões A–E + redação</span><span class="chip">prova 25/04/2027 (provável)</span>
      </div>
      <p class="small muted mt-12">${p.doneCount} atividades concluídas · ${p.questions} questões · ${p.redacoes} redações · ${state.taf.length} registros de TAF</p>
    </div>
    <div class="list mt-12">
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="apostila"><div class="grow"><div class="strong">📖 Apostila PCTO — 123 tópicos</div><div class="xs muted">Teoria própria tópico a tópico, com pontos-chave e fonte oficial</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="concurso"><div class="grow"><div class="strong">📋 Meu concurso — Oficial Investigador</div><div class="xs muted">Vagas, requisitos, prova, TAF, etapas e cronograma</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="cronograma"><div class="grow"><div class="strong">🗓️ Cronograma completo</div><div class="xs muted">As 17 semanas: foco, redação, TAF e dias</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="materiais"><div class="grow"><div class="strong">📚 Materiais de estudo</div><div class="xs muted">Onde estudar cada disciplina (links verificados)</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="taf"><div class="grow"><div class="strong">🏃 TAF</div><div class="xs muted">Índices, treino e evolução</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="evolucao"><div class="grow"><div class="strong">📈 Evolução</div><div class="xs muted">Aderência, acerto e tempo por disciplina</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="avisos"><div class="grow"><div class="strong">🔔 Avisos oficiais</div><div class="xs muted">Editais, prazos e retificações</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="conteudo"><div class="grow"><div class="strong">🗺️ Mapa de conhecimento</div><div class="xs muted">Disciplinas, tópicos e materiais verificados</div></div>${icon('chevron')}</button>
      <button class="list-item" style="width:100%;text-align:left" data-action="nav" data-route="ajustes"><div class="grow"><div class="strong">⚙️ Ajustes e backup</div><div class="xs muted">Perfil, exportar/importar dados, resetar</div></div>${icon('chevron')}</button>
    </div>
    <div class="why-box mt-12">Este app não inventa fontes: questões oficiais, materiais e links passam por verificação; questões autorais aparecem identificadas. A apostila é texto de apoio próprio com fonte oficial em cada tópico. As decisões do motor são explicadas em "Por que isso hoje?".</div>`;
}

// ======================= AJUSTES =======================
function renderAjustes() {
  const p = state.perfil;
  return `${topbar('Ajustes')}
    <button class="back-btn" data-action="nav" data-route="mais">${icon('back')} Voltar</button>
    <div class="card">
      <h2>Perfil e disponibilidade</h2>
      <div class="field mt-12"><label for="perfil-nome">Nome (opcional)</label><input class="input" id="perfil-nome" value="${esc(p.nome || '')}" data-input="perfil-nome" /></div>
      <div class="field"><label for="perfil-tempo">Tempo disponível por dia</label>
        <select class="select" id="perfil-tempo" data-change="perfil-tempo">${[60, 90, 120, 150, 180, 210].map(v => `<option value="${v}" ${Number(p.tempoDiarioMin) === v ? 'selected' : ''}>${formatMinutes(v)}</option>`).join('')}</select>
      </div>
      <div class="field"><label for="perfil-sexo">Sexo (apenas para índices do TAF)</label>
        <select class="select" id="perfil-sexo" data-change="set-sexo"><option value="">Prefiro não informar</option><option value="m" ${p.sexo === 'm' ? 'selected' : ''}>Masculino</option><option value="f" ${p.sexo === 'f' ? 'selected' : ''}>Feminino</option></select>
      </div>
      <div class="field"><label for="perfil-inicio">Início do plano</label><input class="input" id="perfil-inicio" type="date" value="${p.dataInicio}" data-change="perfil-inicio" /></div>
      <div class="field"><label for="perfil-prova">Data da prova (provável)</label><input class="input" id="perfil-prova" type="date" value="${p.dataProva}" data-change="perfil-prova" /><span class="xs muted">Status atual: ${esc(p.dataProvaStatus)}. O cronograma segue as datas prováveis do Anexo I; alterar a data aqui afeta a contagem e o modo pós-prova, mas não recompõe as 17 semanas nesta versão.</span></div>
      <button class="btn btn-block" data-action="save-perfil">Salvar alterações</button>
    </div>
    <div class="card">
      <h3>Backup dos seus dados</h3>
      <p class="small muted mt-8">Tudo fica salvo apenas neste navegador (localStorage). Exporte um backup para não perder o progresso.</p>
      <div class="btn-row mt-12">
        <button class="btn btn-secondary" data-action="export-state">Exportar backup</button>
        <label class="btn btn-secondary" style="margin:0">Importar backup<input type="file" id="import-file" accept="application/json" style="display:none" data-change="import-file" /></label>
      </div>
      <div class="divider"></div>
      <button class="btn btn-danger btn-sm" data-action="reset-state">Apagar todos os dados e começar do zero</button>
    </div>
    <div class="card card-soft">
      <h3>Sobre os dados deste app</h3>
      <p class="xs muted mt-8">Edital: Cebraspe, Edital nº 1 – PCTO – Oficial Investigador, 17/12/2026 (DOE-TO nº 7.206, 18/12/2026). Questões: 132 oficiais do Cebraspe (gabaritos oficiais) + 24 autorais identificadas. Apostila: 123 tópicos com fonte oficial. Materiais: 58 recursos (57 links verificados + 1 de acesso manual). Incidência e prioridades: Documento 4. Metodologia e cronograma: Documentos 6 e 7. Auditoria da pesquisa: 26/26 checagens; ver Documento 10. Sem telemetria, sem servidor, sem IA generativa nesta versão.</p>
    </div>
    <p class="footer-note">Central Inteligente de Preparação PCTO · versão 1.1 · dados de referência 28/12/2026</p>`;
}

// ======================= ROUTER / RENDER =======================
function screenHTML() {
  switch (route.name) {
    case 'today': return renderToday();
    case 'activity': return renderActivity();
    case 'quiz': return quizHTML();
    case 'questoes': return renderQuestoesTab();
    case 'review': return renderReview();
    case 'redacao': return redacaoHTML(null);
    case 'taf': return renderTaf();
    case 'cronograma': return renderCronograma();
    case 'concurso': return renderConcurso();
    case 'materiais': return renderMateriais();
    case 'apostila': return renderApostila();
    case 'evolucao': return renderEvolucao();
    case 'avisos': return renderAvisos();
    case 'conteudo': return renderConteudo();
    case 'ajustes': return renderAjustes();
    case 'mais': return renderMais();
    default: return renderToday();
  }
}

function render() {
  viewEl.innerHTML = screenHTML();
  renderNav();
  updateTimers();
}

function updateTimers() {
  const el = document.getElementById('timer-display');
  if (el && session) el.textContent = formatTime(sessionElapsedMs() / 1000);
  const qel = document.getElementById('quiz-timer');
  if (qel && quiz && !quiz.finished) qel.textContent = formatTime((Date.now() - quiz.startedAt) / 1000);
}

// ======================= EVENTOS =======================
function onClick(e) {
  const btn = e.target.closest('[data-action]');
  if (!btn) return;
  const action = btn.dataset.action;
  const id = btn.dataset.id;
  switch (action) {
    case 'nav': {
      const r = btn.dataset.route;
      if (r === 'redacao') initRedacaoDraft(null);
      navigate(r);
      break;
    }
    case 'open-apostila': {
      openApostila(btn.dataset.disc || null, btn.dataset.topico || null);
      break;
    }
    case 'nav-review': {
      navigate('review');
      break;
    }
    case 'nav-taf-record': navigate('taf'); break;
    case 'dismiss-onboarding': state.perfil.onboarding = false; save(); render(); break;
    case 'open-activity': openActivity(id); break;
    case 'skip-activity': {
      const act = findActivityAnyDay(id);
      if (act && confirm(`Pular a atividade "${act.titulo}"? Ela não será reprogramada automaticamente.`)) {
        skipAct(act); toast('Atividade pulada.'); render();
      }
      break;
    }
    case 'pause-session': {
      if (!session) break;
      if (session.paused) { session.paused = false; session.resumeAt = Date.now(); }
      else { session.accumulatedMs += Date.now() - session.resumeAt; session.paused = true; }
      render();
      break;
    }
    case 'complete-activity': {
      const notaEl = document.getElementById('nota-ativ');
      if (session && notaEl && notaEl.value) state.__notaTemp = notaEl.value;
      completeCurrentActivity();
      break;
    }
    case 'select-option': {
      if (!quiz || quiz.finished) break;
      const q = quiz.questions[quiz.idx];
      if (quiz.instant && quiz.confirmed[q.id]) break;
      quiz.selected[q.id] = btn.dataset.letter;
      render();
      break;
    }
    case 'quiz-confirm': {
      if (!quiz) break;
      const q = quiz.questions[quiz.idx];
      if (!(q.id in quiz.selected)) break;
      quiz.confirmed[q.id] = true;
      render();
      break;
    }
    case 'set-cause': {
      if (!quiz) break;
      const q = quiz.questions[quiz.idx];
      quiz.causes[q.id] = btn.dataset.cause;
      render();
      break;
    }
    case 'quiz-next': {
      if (!quiz) break;
      const q = quiz.questions[quiz.idx];
      if (quiz.instant) { if (!quiz.confirmed[q.id]) break; ensureRecorded(q); }
      if (quiz.idx < quiz.questions.length - 1) { quiz.idx++; render(); }
      else if (quiz.instant) finishQuiz();
      break;
    }
    case 'quiz-prev': { if (quiz && quiz.idx > 0) { quiz.idx--; render(); } break; }
    case 'quiz-finish': finishQuiz(); break;
    case 'quiz-exit': {
      if (route.name === 'quiz' && quiz && !quiz.finished && (quiz.idx > 0 || Object.keys(quiz.selected).length > 0)) {
        if (!confirm('Sair do quiz? O progresso desta sessão não será salvo.')) break;
      }
      exitQuiz();
      break;
    }
    case 'start-free-quiz': {
      const disc = document.getElementById('free-disc')?.value;
      const count = Number(document.getElementById('free-count')?.value || 10);
      startFreeQuiz(disc, count);
      break;
    }
    case 'start-simulado': {
      const count = Number(document.getElementById('sim-count')?.value || 20);
      const escopo = document.getElementById('sim-escopo')?.value || 'geral';
      startSimulado(count, escopo);
      break;
    }
    case 'start-diagnostico': startDiagnostico(); break;
    case 'quick-practice': {
      startFreeQuiz(btn.dataset.disc, 5);
      break;
    }
    case 'refazer-erro': {
      const q = DATA.qById.get(btn.dataset.qid);
      if (q) startQuizWithQuestions([q], `Refazer — ${q.disciplina}`);
      break;
    }
    case 'rate-review': {
      completeReview(state, id, btn.dataset.rating, todayISO());
      save();
      toast(btn.dataset.rating === 'dificil' ? 'Voltará amanhã.' : 'Revisão reagendada.');
      render();
      break;
    }
    case 'save-redacao': saveRedacao(); break;
    case 'copy-redacao': {
      const r = redacaoResultado;
      if (!r) break;
      const tema = DATA.temas.temas.find(t => t.id === r.temaId) || { titulo: r.titulo, comando: '' };
      const a = analisarRedacao(r.texto, tema);
      const txt = `REDAÇÃO — ${r.titulo}\n${tema.comando ? `Comando: ${tema.comando}\n` : ''}Data: ${r.data}\n\n${r.texto}\n\n--- RELATÓRIO DE CORREÇÃO ASSISTIDA (não é nota oficial) ---\nLinhas: ${a.linhas} | Palavras: ${a.palavras} | NC: ${r.nc}/20 | NE: ${r.ne} | NPD estimado: ${Number(r.npd).toFixed(2)}\nLinhas de análise:\n${a.diag.map(d => `- [${d.tipo}] ${d.texto}`).join('\n')}\n\nRubrica autoavaliada (0–4): ${r.criterios.map((v, i) => `${REDACAO_CRITERIOS[i]?.label || i}=${v}`).join('; ')}`;
      copiarTexto(txt).then(ok => {
        if (ok) toast('Texto e relatório copiados.');
        else { mostrarFallbackCopia(txt); toast('Cópia automática bloqueada — copie na caixa aberta.'); }
      });
      break;
    }
    case 'close-copy-fallback': {
      document.getElementById('copy-fallback')?.classList.remove('show');
      break;
    }
    case 'new-redacao': initRedacaoDraft(null); redacaoResultado = null; render(); break;
    case 'complete-redacao-exit': {
      if (redacaoDraft?.activityId) {
        const act = findActivityAnyDay(redacaoDraft.activityId);
        if (act && state.atividades[act.id]?.status !== 'concluida') {
          if (!confirm('Sair sem salvar a redação? A atividade não será concluída.')) break;
        }
      }
      redacaoResultado = null; redacaoDraft = null;
      navigate('today');
      break;
    }
    case 'save-taf': saveTaf(); break;
    case 'validate-aviso': {
      state.avisosStatus[id] = btn.dataset.status;
      save();
      toast(btn.dataset.status === 'confirmado' ? 'Aviso confirmado.' : 'Aviso descartado.');
      render();
      break;
    }
    case 'save-perfil': savePerfil(); break;
    case 'export-state': exportState(state); toast('Backup exportado.'); break;
    case 'reset-state': {
      if (confirm('Apagar todos os dados e começar do zero? Esta ação não pode ser desfeita.')) {
        state = resetState();
        sessions = {}; session = null; quiz = null; redacaoDraft = null; redacaoResultado = null; tafDraft = {};
        save();
        navigate('today');
        toast('Dados apagados.');
      }
      break;
    }
  }
}

function skipAct(act) {
  state.atividades[act.id] = { ...(state.atividades[act.id] || {}), status: 'pulada', skippedAt: new Date().toISOString() };
  save();
}

function saveTaf() {
  const rec = {
    id: `taf-${Date.now()}`, data: todayISO(),
    flexao: tafDraft.flexao !== undefined && tafDraft.flexao !== '' ? Number(tafDraft.flexao) : null,
    abdominal: tafDraft.abdominal !== undefined && tafDraft.abdominal !== '' ? Number(tafDraft.abdominal) : null,
    shuttle: tafDraft.shuttle !== undefined && tafDraft.shuttle !== '' ? Number(tafDraft.shuttle) : null,
    corrida: tafDraft.corrida !== undefined && tafDraft.corrida !== '' ? Number(tafDraft.corrida) : null,
    obs: tafDraft.obs || '',
  };
  if (rec.flexao === null && rec.abdominal === null && rec.shuttle === null && rec.corrida === null) { toast('Preencha ao menos um resultado.'); return; }
  state.taf.push(rec);
  save();
  tafDraft = {};
  toast('Registro do TAF salvo.');
  render();
}

function savePerfil() {
  const nome = document.getElementById('perfil-nome')?.value || '';
  const tempo = Number(document.getElementById('perfil-tempo')?.value || 150);
  const inicio = document.getElementById('perfil-inicio')?.value;
  const prova = document.getElementById('perfil-prova')?.value;
  state.perfil.nome = nome.trim();
  state.perfil.tempoDiarioMin = tempo;
  if (inicio) state.perfil.dataInicio = inicio;
  if (prova) state.perfil.dataProva = prova;
  save();
  toast('Ajustes salvos.');
  render();
}

function onInput(e) {
  const el = e.target;
  const key = el.dataset.input;
  if (!key) return;
  if (key === 'redacao-texto') {
    if (!redacaoDraft) return;
    redacaoDraft.texto = el.value;
    atualizarPreviewRedacao();
  } else if (key === 'redacao-ne') {
    if (redacaoDraft) { redacaoDraft.ne = Math.max(0, Number(el.value || 0)); atualizarPreviewRedacao(); }
  } else if (key === 'nota-teoria') {
    if (route.name === 'activity' && route.act) {
      state.notas = state.notas || {};
      state.notas[route.act.id] = el.value;
      save();
    }
  } else if (key.startsWith('taf-')) {
    const field = key.replace('taf-', '');
    tafDraft[field] = el.value;
  }
}

function onChange(e) {
  const el = e.target;
  const key = el.dataset.change;
  if (el.dataset.redacaoCrit !== undefined) {
    if (redacaoDraft) {
      redacaoDraft.criterios[Number(el.dataset.redacaoCrit)] = Number(el.value);
      atualizarPreviewRedacao();
    }
    return;
  }
  if (el.id === 'tema-select' && redacaoDraft) {
    const tema = DATA.temas.temas.find(t => t.id === el.value);
    if (tema) {
      redacaoDraft.temaId = tema.id; redacaoDraft.titulo = tema.titulo; redacaoDraft.comando = tema.comando; redacaoDraft.fonte = tema.fonte;
      render();
    }
    return;
  }
  if (!key) return;
  if (key === 'set-sexo') {
    state.perfil.sexo = el.value || '';
    save();
    render();
  } else if (key === 'perfil-tempo') {
    state.perfil.tempoDiarioMin = Number(el.value || 150);
    save(); toast('Tempo diário atualizado.');
  } else if (key === 'perfil-inicio') {
    if (el.value) { state.perfil.dataInicio = el.value; save(); toast('Data de início atualizada.'); }
  } else if (key === 'perfil-prova') {
    if (el.value) { state.perfil.dataProva = el.value; save(); toast('Data da prova atualizada (provável).'); }
  } else if (key === 'import-file') {
    const file = el.files?.[0];
    if (!file) return;
    importState(file).then(imported => {
      state = imported;
      save();
      toast('Backup importado.');
      navigate('today');
    }).catch(err => { console.error(err); toast('Arquivo inválido.'); });
    el.value = '';
  }
}

function onKeyDown(e) {
  if (route.name !== 'quiz' || !quiz || quiz.finished) return;
  const tag = (e.target?.tagName || '').toLowerCase();
  if (['input', 'textarea', 'select'].includes(tag)) return;
  const q = quiz.questions[quiz.idx];
  const k = e.key.toUpperCase();
  if (['A', 'B', 'C', 'D', 'E'].includes(k) && !e.ctrlKey && !e.metaKey && !e.altKey) {
    if (quiz.instant && quiz.confirmed[q.id]) return;
    quiz.selected[q.id] = k;
    render();
    e.preventDefault();
    return;
  }
  if (e.key === 'Enter') {
    if (quiz.instant) {
      if (!quiz.confirmed[q.id]) {
        if (q.id in quiz.selected) { quiz.confirmed[q.id] = true; render(); e.preventDefault(); }
      } else {
        const nx = document.querySelector('[data-action="quiz-next"]');
        if (nx) { nx.click(); e.preventDefault(); }
      }
    } else {
      const nx = document.querySelector('[data-action="quiz-next"], [data-action="quiz-finish"]');
      if (nx) { nx.click(); e.preventDefault(); }
    }
  } else if (e.key === 'ArrowRight' && !quiz.instant) {
    const nx = document.querySelector('[data-action="quiz-next"]'); if (nx) nx.click();
  } else if (e.key === 'ArrowLeft' && !quiz.instant) {
    const prev = document.querySelector('[data-action="quiz-prev"]'); if (prev && !prev.disabled) prev.click();
  }
}

// ======================= BOOT =======================
async function boot() {
  viewEl = document.getElementById('view');
  navEl = document.getElementById('bottom-nav');
  sideNavEl = document.getElementById('side-nav');
  state = loadState();
  try {
    DATA = await loadData();
  } catch (err) {
    console.error(err);
    viewEl.innerHTML = `<div class="card"><h2>Não foi possível carregar os dados</h2><p class="muted mt-8">Verifique se o app está sendo servido por um servidor local (não abra o arquivo index.html diretamente via file://). Erro: ${esc(String(err.message || err))}</p></div>`;
    return;
  }
  if (state.planoVersao !== DATA.plano.meta.versao) {
    if (Object.keys(state.atividades || {}).length) {
      state.atividades = {};
      state.sessoes = [];
    }
    state.planoVersao = DATA.plano.meta.versao;
    save();
  }
  document.addEventListener('click', onClick);
  document.addEventListener('keydown', onKeyDown);
  viewEl.addEventListener('input', onInput);
  viewEl.addEventListener('change', onChange);
  setInterval(updateTimers, 1000);
  render();

  if ('serviceWorker' in navigator) {
    const registerSW = () => navigator.serviceWorker.register('./sw.js').catch(err => console.warn('SW falhou:', err));
    if (document.readyState === 'complete') registerSW();
    else window.addEventListener('load', registerSW);
  }
}
boot();
