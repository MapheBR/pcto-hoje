// Persistência local-first (localStorage) + utilitários de data.
const KEY = 'pcto_state_v1';

export function defaultState() {
  return {
    version: 1,
    perfil: {
      nome: '',
      tempoDiarioMin: 150,
      dataInicio: '2026-12-28',
      dataProva: '2027-04-25',
      dataProvaStatus: 'provável',
      diaLeve: 0, // domingo
      onboarding: true,
    },
    atividades: {},      // activityId -> {status, completedAt, tempoSeg, nota, origem}
    tentativas: {},      // questionId -> [{data, resposta, correta, causa, confianca}]
    erros: {},           // questionId -> {causa, ultimaData, acertosSeguidos, resolvido}
    revisoes: [],        // itens de revisão espaçada
    redacoes: [],
    taf: [],
    avisosStatus: {},    // avisoId -> 'confirmado' | 'descartado'
    notas: {},           // activityId -> texto do resumo/anotação da teoria
    resumos: {},         // topicoId -> {texto, data, titulo, disciplina}
    diagnostico: null,   // último diagnóstico inicial {data,total,answered,correct,byDisc}
    sessoes: [],         // log de conclusões
    planoVersao: null,   // versão do plano carregado (migração de atividades)
    criadoEm: new Date().toISOString(),
    atualizadoEm: new Date().toISOString(),
  };
}

export function loadState() {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return defaultState();
    const parsed = JSON.parse(raw);
    const base = defaultState();
    return {
      ...base, ...parsed,
      perfil: { ...base.perfil, ...(parsed.perfil || {}) },
      atividades: parsed.atividades || {},
      tentativas: parsed.tentativas || {},
      erros: parsed.erros || {},
      revisoes: Array.isArray(parsed.revisoes) ? parsed.revisoes : [],
      redacoes: Array.isArray(parsed.redacoes) ? parsed.redacoes : [],
      taf: Array.isArray(parsed.taf) ? parsed.taf : [],
      avisosStatus: parsed.avisosStatus || {},
      notas: parsed.notas || {},
      resumos: parsed.resumos || {},
      diagnostico: parsed.diagnostico || null,
      sessoes: Array.isArray(parsed.sessoes) ? parsed.sessoes : [],
    };
  } catch (e) {
    console.warn('Falha ao carregar estado; usando padrão.', e);
    return defaultState();
  }
}

export function saveState(state) {
  state.atualizadoEm = new Date().toISOString();
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch (e) {
    console.warn('Falha ao salvar estado.', e);
  }
}

export function resetState() {
  localStorage.removeItem(KEY);
  return defaultState();
}

export function exportState(state) {
  const blob = new Blob([JSON.stringify(state, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `pcto-backup-${todayISO()}.json`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export function importState(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const data = JSON.parse(String(reader.result));
        if (!data || typeof data !== 'object' || !data.perfil) throw new Error('Arquivo inválido');
        const base = defaultState();
        const merged = {
          ...base, ...data,
          perfil: { ...base.perfil, ...(data.perfil || {}) },
          atividades: data.atividades || {}, tentativas: data.tentativas || {}, erros: data.erros || {},
          revisoes: Array.isArray(data.revisoes) ? data.revisoes : [], redacoes: Array.isArray(data.redacoes) ? data.redacoes : [],
          taf: Array.isArray(data.taf) ? data.taf : [], avisosStatus: data.avisosStatus || {}, notas: data.notas || {}, resumos: data.resumos || {}, diagnostico: data.diagnostico || null, sessoes: Array.isArray(data.sessoes) ? data.sessoes : [],
        };
        resolve(merged);
      } catch (err) { reject(err); }
    };
    reader.onerror = () => reject(reader.error);
    reader.readAsText(file);
  });
}

// ---------- Datas (evitando fuso horário) ----------
export function todayISO() {
  const q = new URLSearchParams(location.search).get('date');
  if (q && /^\d{4}-\d{2}-\d{2}$/.test(q)) return q;
  const d = new Date();
  const y = d.getFullYear(), m = String(d.getMonth() + 1).padStart(2, '0'), day = String(d.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}
export function isoToDate(iso) { const [y, m, d] = iso.split('-').map(Number); return new Date(y, m - 1, d); }
export function addDays(iso, n) { const d = isoToDate(iso); d.setDate(d.getDate() + n); return toISO(d); }
export function toISO(d) { return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
export function diffDays(a, b) { return Math.round((isoToDate(a) - isoToDate(b)) / 86400000); }
const DIAS = ['domingo', 'segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado'];
const MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
export function formatDateLong(iso) {
  const d = isoToDate(iso);
  return `${DIAS[d.getDay()]}, ${d.getDate()} de ${MESES[d.getMonth()]} de ${d.getFullYear()}`;
}
export function formatDateShort(iso) {
  const d = isoToDate(iso);
  return `${String(d.getDate()).padStart(2, '0')}/${String(d.getMonth() + 1).padStart(2, '0')}`;
}
export function formatTime(sec) {
  sec = Math.max(0, Math.round(sec || 0));
  const m = Math.floor(sec / 60), s = sec % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}
export function formatMinutes(min) {
  min = Math.max(0, Math.round(min || 0));
  if (min < 60) return `${min} min`;
  const h = Math.floor(min / 60), m = min % 60;
  return m ? `${h}h${String(m).padStart(2, '0')}` : `${h}h`;
}
export function esc(str = '') {
  return String(str).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
