/* PythonTrainer — app.js */
"use strict";

let CurrentUser = "";

/* ═══════════════════════════════════════════════════════════════
   CATÁLOGO DE BADGES
   ═══════════════════════════════════════════════════════════════ */
const BADGE_CATALOG = [
  // ── Exercícios ─────────────────────────────────────────────
  { id: "primeiro_passo",         icon: "🐣", name: "Primeiro Passo",   desc: "Concluiu o 1º exercício.",   rarity: "common",    tip: "Complete 1 exercício" },
  { id: "cinco_exercicios",       icon: "⚡", name: "Em Ritmo",         desc: "Concluiu 5 exercícios.",     rarity: "common",    tip: "Complete 5 exercícios" },
  { id: "dez_exercicios",         icon: "🔥", name: "Ritmo Forte",      desc: "Concluiu 10 exercícios.",    rarity: "uncommon",  tip: "Complete 10 exercícios" },
  { id: "vinte_cinco_exercicios", icon: "💪", name: "Determinado",      desc: "Concluiu 25 exercícios.",    rarity: "uncommon",  tip: "Complete 25 exercícios" },
  { id: "cinquenta_exercicios",   icon: "🏆", name: "Persistente",      desc: "Concluiu 50 exercícios.",    rarity: "rare",      tip: "Complete 50 exercícios" },
  { id: "cem_exercicios",         icon: "👑", name: "Centurião",        desc: "Concluiu 100 exercícios.",   rarity: "epic",      tip: "Complete 100 exercícios" },
  // ── Pontos ─────────────────────────────────────────────────
  { id: "cem_pontos",             icon: "💯", name: "Centenário",       desc: "Atingiu 100 pontos.",        rarity: "common",    tip: "Alcance 100 pontos" },
  { id: "duzentos_pontos",        icon: "🚀", name: "Escalador",        desc: "Atingiu 250 pontos.",        rarity: "uncommon",  tip: "Alcance 250 pontos" },
  { id: "quinhentos_pontos",      icon: "💎", name: "Elite",            desc: "Atingiu 500 pontos.",        rarity: "rare",      tip: "Alcance 500 pontos" },
  { id: "mil_pontos",             icon: "🌟", name: "Mestre Python",    desc: "Atingiu 1000 pontos.",       rarity: "legendary", tip: "Alcance 1000 pontos" },
];

const BADGE_MAP = Object.fromEntries(BADGE_CATALOG.map((b) => [b.id, b]));

const LEVEL_TITLES = [
  "", "Iniciante", "Aprendiz", "Praticante", "Desenvolvedor",
  "Pleno", "Sênior", "Expert", "Mestre", "Lenda", "Deus do Python",
];

function getLevelTitle(level) {
  return LEVEL_TITLES[Math.min(level, LEVEL_TITLES.length - 1)] || "Guru";
}

const AVATAR_COLORS = ["#4ec9b0","#569cd6","#c586c0","#ce9178","#dcdcaa","#6a9955","#e87d3e"];

function avatarColor(username) {
  let h = 0;
  for (let i = 0; i < (username || "u").length; i++) {
    h = (h * 31 + (username || "u").charCodeAt(i)) & 0x7fffffff;
  }
  return AVATAR_COLORS[h % AVATAR_COLORS.length];
}

function avatarLetter(name) {
  return (name || "?")[0].toUpperCase();
}

const State = {
  modules: [],
  projects: [],
  currentModule: null,
  currentEx: null,
  currentExList: [],
  currentExIdx: 0,
  hintIndex: 0,
  attempts: 0,
  completed: new Set(),
  currentView: "curso",
  currentTab: "licao",
  currentProject: null,
  bankStats: null,
  bankBatch: 1,
  bankExercises: [],
  bankFiltered: [],
  bankCurrent: null,
  profile: {
    username: "",
    points: 0,
    level: 1,
    completed_exercises: 0,
    badges: [],
  },
};

let editorFree = null;
let editorExercise = null;
let editorExample = null;
let editorProject = null;
let editorBank = null;
let toastTimer = null;

const PY_HINT_WORDS = [
  "print", "input", "len", "range", "enumerate", "sum", "max", "min",
  "list", "dict", "set", "tuple", "str", "int", "float", "bool",
  "if", "elif", "else", "for", "while", "break", "continue",
  "def", "return", "class", "import", "from", "as", "try", "except",
  "with", "open", "json", "map", "filter", "lambda", "pass",
];

const CM_OPTS = {
  mode: "python",
  theme: "dracula",
  lineNumbers: true,
  indentUnit: 4,
  tabSize: 4,
  indentWithTabs: false,
  smartIndent: true,
  autoCloseBrackets: true,
  matchBrackets: true,
  styleActiveLine: true,
  extraKeys: {
    "Tab": (cm) => cm.execCommand("insertSoftTab"),
    "Ctrl-/": "toggleComment",
    "Ctrl-Space": (cm) => autocompleteEditor(cm),
  },
};

document.addEventListener("DOMContentLoaded", async () => {
  initEditors();
  await ensureCurrentUser();
  loadProgressLocal();

  await Promise.all([
    loadModules(),
    loadProjects(),
    loadProfile(),
    loadDailyChallenge(),
    loadRanking(),
    loadHistory(),
    loadBankStats(),
  ]);

  await loadChallengeBankBatch(1);

  renderHomeModules();
  updateProgressBar();
  renderUserPanel();
  setView("curso");

  document.addEventListener("keydown", (event) => {
    if (event.key === "F5" && State.currentView === "editor") {
      event.preventDefault();
      runFreeCode();
    }
  });
});

async function ensureCurrentUser() {
  // Prioridade: usuário autenticado injetado pelo servidor
  if (window.__INITIAL_USER__) {
    CurrentUser = window.__INITIAL_USER__;
    localStorage.setItem("pt_current_user", CurrentUser);
    return;
  }
  // Fallback: localStorage (não deve acontecer se o login estiver ativo)
  const saved = localStorage.getItem("pt_current_user");
  if (saved && saved.trim()) {
    CurrentUser = saved.trim();
    return;
  }
  CurrentUser = window.__INITIAL_USER__ || "usuario";
  localStorage.setItem("pt_current_user", CurrentUser);
}

function askUserName(prefill = "") {
  return new Promise((resolve) => {
    const modal = document.getElementById("userModal");
    const form = document.getElementById("userForm");
    const input = document.getElementById("userNameInput");

    modal.classList.remove("hidden");
    input.value = prefill;
    setTimeout(() => input.focus(), 30);

    const onSubmit = (event) => {
      event.preventDefault();
      const name = sanitizeUserName(input.value);
      if (!name) {
        showToast("Digite um nome válido.", "error");
        return;
      }

      form.removeEventListener("submit", onSubmit);
      modal.classList.add("hidden");
      resolve(name);
    };

    form.addEventListener("submit", onSubmit);
  });
}

function sanitizeUserName(raw) {
  return String(raw || "")
    .trim()
    .replace(/\s+/g, " ")
    .slice(0, 40);
}

async function promptUserChange() {
  const newUser = await askUserName(CurrentUser || "");
  if (!newUser) return;

  CurrentUser = newUser;
  localStorage.setItem("pt_current_user", CurrentUser);
  State.completed = new Set();
  loadProgressLocal();

  await Promise.all([loadProfile(), loadHistory(), loadRanking()]);
  renderModuleList();
  renderHomeModules();
  updateProgressBar();
  showToast(`Perfil alterado para ${CurrentUser}.`, "success");
}

function initEditors() {
  registerPythonHints();

  editorFree = CodeMirror.fromTextArea(document.getElementById("freeEditor"), { ...CM_OPTS });
  editorExercise = CodeMirror.fromTextArea(document.getElementById("exerciseEditor"), { ...CM_OPTS });
  editorProject = CodeMirror.fromTextArea(document.getElementById("projectEditor"), { ...CM_OPTS });
  editorBank = CodeMirror.fromTextArea(document.getElementById("bankEditor"), { ...CM_OPTS });

  editorExample = CodeMirror(document.getElementById("exampleCodeWrapper"), {
    ...CM_OPTS,
    readOnly: true,
  });

  editorFree.setValue(getDefaultFreeCode());
}

function registerPythonHints() {
  if (!CodeMirror || !CodeMirror.registerHelper) return;
  CodeMirror.registerHelper("hint", "python", (cm) => {
    const cursor = cm.getCursor();
    const token = cm.getTokenAt(cursor);
    const start = token.start;
    const end = cursor.ch;
    const current = token.string.slice(0, end - start);

    const words = [...new Set([...PY_HINT_WORDS, ...collectWordsFromEditor(cm)])];
    const filtered = words.filter((word) => word.startsWith(current) && word !== current).sort();

    return {
      list: filtered,
      from: CodeMirror.Pos(cursor.line, start),
      to: CodeMirror.Pos(cursor.line, end),
    };
  });
}

function collectWordsFromEditor(cm) {
  const text = cm.getValue();
  const matches = text.match(/[A-Za-z_][A-Za-z0-9_]*/g) || [];
  return matches.slice(-200);
}

function autocompleteEditor(cmOrEditor) {
  const cm = cmOrEditor && typeof cmOrEditor.getValue === "function" ? cmOrEditor : null;
  if (!cm || !cm.showHint) return;
  cm.showHint({ hint: CodeMirror.hint.python, completeSingle: false });
}

function getDefaultFreeCode() {
  return `# Bem-vindo ao PythonTrainer!\n# Escreva, execute e evolua com feedback automatico.\n\nprint("Hello, Hélio!")\nfor i in range(1, 4):\n    print(f"Iteracao {i}")\n`;
}

function formatEditorCode(kind) {
  const editor = kind === "exercise"
    ? editorExercise
    : kind === "project"
      ? editorProject
      : kind === "bank"
        ? editorBank
        : editorFree;
  if (!editor) return;

  const code = editor.getValue();
  const formatted = simplePythonFormat(code);
  editor.setValue(formatted);
  showToast("Codigo formatado.", "success");
}

function simplePythonFormat(code) {
  const lines = code.replace(/\t/g, "    ").split("\n");
  return lines
    .map((line) => line.replace(/\s+$/g, ""))
    .join("\n")
    .replace(/\n{3,}/g, "\n\n");
}

function resetFreeCode() {
  editorFree.setValue(getDefaultFreeCode());
  setOutput("freeOutput", '<span class="output-placeholder">Pressione <strong>Executar</strong> ou <kbd>F5</kbd> para rodar o codigo...</span>');
}

async function apiGet(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

async function apiPost(url, data) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

async function loadModules() {
  State.modules = await apiGet("/api/modules");
  renderModuleList();

  let total = 0;
  State.modules.forEach((mod) => {
    total += mod.num_exercises + mod.num_challenges;
  });
  const statEl = document.getElementById("statExercises");
  if (statEl) statEl.textContent = total;
}

async function loadProjects() {
  State.projects = await apiGet("/api/projects");
  renderProjectGrid();
}

async function loadProfile() {
  const profile = await apiGet(`/api/profile?username=${encodeURIComponent(CurrentUser)}`);
  State.profile = profile;
  renderUserPanel();
}

async function loadDailyChallenge() {
  const data = await apiGet("/api/daily_challenge");
  const box = document.getElementById("dailyChallengeBox");
  if (!box) return;

  if (!data || !data.title) {
    box.innerHTML = "Desafio diario indisponivel no momento.";
    return;
  }

  box.innerHTML = `
    <div class="daily-title">${escHtml(data.title)}</div>
    <div class="daily-desc">${escHtml(data.description)}</div>
    <div class="daily-points"><i class="fa fa-star"></i> ${data.points} pts</div>
  `;
}

async function loadRanking() {
  const ranking = await apiGet("/api/leaderboard?limit=5");
  const box = document.getElementById("rankingBox");
  if (!box) return;
  if (!ranking.length) {
    box.innerHTML = '<p style="color:var(--text-secondary);font-size:13px">Nenhum usuário no ranking ainda.<br>Cadastre-se e complete exercícios!</p>';
    return;
  }
  const medals = ["🥇","🥈","🥉"];
  box.innerHTML = ranking.map((row, i) => {
    const badgeIcons = (row.badges || []).slice(0, 3)
      .map((b) => BADGE_MAP[b.badge]?.icon || "").join("");
    return `
      <div class="ranking-row" style="cursor:pointer" onclick="openProfileModal('${escHtml(row.username)}')">
        <span>${medals[i] || "#" + (i+1)} ${escHtml(row.display_name || row.username)}</span>
        <span style="display:flex;align-items:center;gap:6px">
          ${badgeIcons ? `<span style="font-size:13px">${badgeIcons}</span>` : ""}
          <strong>${row.points} pts</strong>
        </span>
      </div>`;
  }).join("") + `
    <div style="text-align:center;margin-top:12px">
      <button class="btn-secondary" onclick="setView('ranking')" style="font-size:12px;padding:6px 14px">
        <i class="fa fa-trophy"></i> Ver ranking completo
      </button>
    </div>`;
}

async function loadHistory() {
  const history = await apiGet(`/api/history?username=${encodeURIComponent(CurrentUser)}&limit=20`);
  renderHistory(history);
}

async function loadBankStats() {
  try {
    State.bankStats = await apiGet("/api/exercise-bank/stats");
    renderBankPagination();
  } catch (_) {
    State.bankStats = { batches: 1 };
  }
}

async function loadChallengeBankBatch(batch) {
  const current = Math.max(1, Number(batch || 1));
  const payload = await apiGet(`/api/exercise-bank?batch=${current}`);
  State.bankBatch = payload.batch;
  State.bankExercises = payload.exercises || [];

  populateBankCategoryFilter();
  applyBankFilters();

  const info = document.getElementById("bankBatchInfo");
  if (info) info.textContent = `Lote ${State.bankBatch} de ${State.bankStats?.batches || "?"}`;
}

function populateBankCategoryFilter() {
  const sel = document.getElementById("bankCategoryFilter");
  if (!sel) return;
  const current = sel.value;

  const cats = [...new Set(State.bankExercises.map((e) => e.category).filter(Boolean))].sort();
  sel.innerHTML = '<option value="">Todas as categorias</option>';
  cats.forEach((cat) => {
    const opt = document.createElement("option");
    opt.value = cat;
    opt.textContent = cat;
    sel.appendChild(opt);
  });
  sel.value = current;
}

function applyBankFilters() {
  const category = document.getElementById("bankCategoryFilter")?.value || "";
  const difficulty = document.getElementById("bankDifficultyFilter")?.value || "";
  const type = document.getElementById("bankTypeFilter")?.value || "";

  State.bankFiltered = State.bankExercises.filter((ex) => {
    if (category && ex.category !== category) return false;
    if (difficulty && ex.difficulty !== difficulty) return false;
    if (type && ex.challenge_type !== type) return false;
    return true;
  });

  if (State.bankCurrent && !State.bankFiltered.some((ex) => ex.uid === State.bankCurrent.uid)) {
    State.bankCurrent = null;
  }

  renderBankList();
}

function renderBankPagination() {
  const wrap = document.getElementById("bankPagination");
  if (!wrap) return;
  const total = State.bankStats?.batches || 1;

  wrap.innerHTML = "";
  for (let i = 1; i <= total; i++) {
    const btn = document.createElement("button");
    btn.className = `page-btn${i === State.bankBatch ? " active" : ""}`;
    btn.textContent = String(i);
    btn.onclick = async () => {
      await loadChallengeBankBatch(i);
      renderBankPagination();
    };
    wrap.appendChild(btn);
  }
}

function renderBankList() {
  const list = document.getElementById("bankList");
  if (!list) return;
  list.innerHTML = "";

  if (!State.bankFiltered.length) {
    list.innerHTML = '<p style="color:var(--text-muted);padding:12px;">Nenhum desafio encontrado com os filtros atuais.</p>';
    return;
  }

  State.bankFiltered.forEach((ex) => {
    const card = document.createElement("div");
    card.className = `exercise-card bank-card${State.bankCurrent?.uid === ex.uid ? " active" : ""}`;
    card.onclick = () => openBankExercise(ex.uid);
    card.innerHTML = `
      <div class="ec-number">#${ex.id}</div>
      <div class="ec-body">
        <div class="ec-title">${escHtml(ex.title)}</div>
        <div class="ec-desc">${escHtml(ex.category)} • ${escHtml(ex.challenge_type)}</div>
        <div class="ec-meta"><span class="difficulty ${ex.difficulty}">${escHtml(ex.difficulty)}</span></div>
      </div>
      <i class="fa fa-chevron-right ec-arrow"></i>
    `;
    list.appendChild(card);
  });

  if (!State.bankCurrent) openBankExercise(State.bankFiltered[0].uid);
}

function openBankExercise(uid) {
  const exercise = State.bankFiltered.find((e) => e.uid === uid) || State.bankExercises.find((e) => e.uid === uid);
  if (!exercise) return;

  State.bankCurrent = exercise;
  renderBankList();

  document.getElementById("bankDetailTitle").textContent = `${exercise.uid} — ${exercise.title}`;
  document.getElementById("bankDiff").innerHTML = `<span class="difficulty ${exercise.difficulty}">${exercise.difficulty}</span>`;
  document.getElementById("bankDetailMeta").textContent = `${exercise.category} • ${exercise.challenge_type}`;
  document.getElementById("bankDetailDesc").innerHTML = `<p>${escHtml(exercise.description || "")}</p>`;

  const rules = (exercise.rules || []).map((r) => `<li>${escHtml(r)}</li>`).join("");
  document.getElementById("bankDetailRules").innerHTML = `<h4>Regras</h4><ul>${rules}</ul>`;

  const hints = (exercise.hints || []).map((h) => `<li>${escHtml(h)}</li>`).join("");
  const hintsEl = document.getElementById("bankDetailHints");
  if (hints) {
    hintsEl.classList.remove("hidden");
    hintsEl.innerHTML = `<strong>Dicas:</strong><ul>${hints}</ul>`;
  } else {
    hintsEl.classList.add("hidden");
  }

  const cases = (exercise.test_cases || []).map((tc, i) => `<div><strong>Teste ${i + 1}:</strong> input=${escHtml(JSON.stringify(tc.input))} expected=${escHtml(JSON.stringify(tc.expected_output))}</div>`).join("");
  document.getElementById("bankDetailCases").innerHTML = `<div class="example-header"><span><i class="fa fa-vial"></i> Casos de Teste</span></div><div style="padding:8px 12px;">${cases}</div>`;

  editorBank.setValue(`${exercise.function_signature}\n    # TODO: implemente aqui\n    pass\n`);
  setOutput("bankOutput", '<span class="output-placeholder">Execute para testar e depois clique em Corrigir.</span>');
  const checkBox = document.getElementById("bankCheckResults");
  checkBox.classList.add("hidden");
}

function resetBankCode() {
  if (!State.bankCurrent) return;
  editorBank.setValue(`${State.bankCurrent.function_signature}\n    # TODO: implemente aqui\n    pass\n`);
}

async function runBankCode() {
  if (!State.bankCurrent) return;
  const code = editorBank.getValue();
  if (!code.trim()) return;

  setOutput("bankOutput", '<span class="loading"></span> Executando...');
  const result = await apiPost("/api/execute", {
    username: CurrentUser,
    context: "bank",
    exercise_id: State.bankCurrent.uid,
    code,
  });
  displayOutput("bankOutput", result);
}

async function checkBankSolution() {
  if (!State.bankCurrent) return;
  const code = editorBank.getValue().trim();
  if (!code) return;

  const result = await apiPost("/api/check_bank_exercise", {
    username: CurrentUser,
    exercise_uid: State.bankCurrent.uid,
    code,
  });

  const box = document.getElementById("bankCheckResults");
  const header = document.getElementById("bankCheckHeader");
  const body = document.getElementById("bankCheckBody");
  box.classList.remove("hidden", "success", "error");

  if (result.all_passed) {
    box.classList.add("success");
    header.innerHTML = `<i class="fa fa-check-circle"></i> ${result.message}`;
    body.innerHTML = `Pontos ganhos: <strong>${result.points_added || 0}</strong>`;
    showToast(`Desafio validado! +${result.points_added || 0} pontos`, "success");
  } else {
    box.classList.add("error");
    header.innerHTML = `<i class="fa fa-times-circle"></i> ${result.message}`;
    body.innerHTML = (result.results || [])
      .filter((r) => !r.passed)
      .map((r) => `<div class="feedback-test-row"><strong>Teste ${r.test}</strong><div>Atual: <code>${escHtml(r.actual || "")}</code></div><div>Esperado: <code>${escHtml(r.expected || "")}</code></div>${r.friendly_error ? `<div class="friendly-error">${escHtml(r.friendly_error)}</div>` : ""}</div>`)
      .join("");
  }

  if (result.profile) {
    State.profile = result.profile;
    renderUserPanel();
    await loadRanking();
  }
}

function renderUserPanel() {
  const nameEl  = document.getElementById("userName");
  const levelEl = document.getElementById("userLevel");
  const displayName = window.__INITIAL_DISPLAY__ || CurrentUser || "Usuário";

  if (nameEl) {
    nameEl.textContent = displayName;
    nameEl.style.cursor = "pointer";
    nameEl.title = "Ver meu perfil";
    nameEl.onclick = () => openProfileModal(CurrentUser);
  }
  if (levelEl) {
    levelEl.textContent = `Nv.${State.profile.level} · ${State.profile.points} pts · ${State.profile.badges.length} 🏅`;
  }

  const goalsEl = document.getElementById("goalsList");
  if (!goalsEl) return;

  const nextLevelPoints = State.profile.level * 120;
  const remaining = Math.max(0, nextLevelPoints - State.profile.points);

  goalsEl.innerHTML = `
    <div class="goal-item">✅ Exercícios concluídos: <strong>${State.profile.completed_exercises}</strong></div>
    <div class="goal-item">⬆️ Pts para próx. nível: <strong>${remaining}</strong></div>
    <div class="goal-item">🏅 Conquistas: <strong>${State.profile.badges.length}/${BADGE_CATALOG.length}</strong></div>
  `;
}

function renderHistory(rows) {
  const list = document.getElementById("historyList");
  if (!list) return;

  if (!rows || rows.length === 0) {
    list.innerHTML = '<div class="history-empty">Nenhuma execucao ainda.</div>';
    return;
  }

  list.innerHTML = rows
    .map((row) => {
      const status = Number(row.success) === 1 ? "ok" : "fail";
      const icon = status === "ok" ? "fa-check-circle" : "fa-circle-xmark";
      const codePreview = escHtml((row.code || "").split("\n")[0] || "(sem codigo)");
      return `
        <div class="history-item ${status}">
          <div class="history-top">
            <i class="fa ${icon}"></i>
            <span>${escHtml(row.context || "editor")}</span>
            <small>${escHtml((row.created_at || "").replace("T", " "))}</small>
          </div>
          <div class="history-code">${codePreview}</div>
        </div>
      `;
    })
    .join("");
}

function renderModuleList() {
  const list = document.getElementById("moduleList");
  list.innerHTML = "";

  State.modules.forEach((mod) => {
    const isActive = State.currentModule && State.currentModule.id === mod.id;
    const isDone = isModuleDone(mod.id);
    const item = document.createElement("div");

    item.className = `module-item${isActive ? " active" : ""}${isDone ? " completed" : ""}`;
    item.onclick = () => openModule(mod.id);

    item.innerHTML = `
      <span class="module-item-icon">${mod.icon}</span>
      <div class="module-item-text">
        <div class="module-item-title">${mod.title}</div>
        <div class="module-item-meta">${mod.num_exercises} exercicios</div>
      </div>
      ${isDone ? '<i class="fa fa-check-circle module-item-check"></i>' : ""}
    `;

    list.appendChild(item);
  });
}

function isModuleDone(moduleId) {
  if (!State._moduleDetails || !State._moduleDetails[moduleId]) return false;
  const module = State._moduleDetails[moduleId];
  const ids = [...(module.exercises || []).map((e) => e.id), ...(module.challenges || []).map((c) => c.id)];
  if (!ids.length) return false;
  const done = ids.filter((id) => State.completed.has(id)).length;
  return done >= Math.ceil(ids.length / 2);
}

function setView(name) {
  State.currentView = name;
  document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));

  // "menu" e "curso" ambos ativam botão "curso" quando módulo está aberto
  const navTarget = name === "menu" ? "menu" : name;
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === navTarget);
  });

  if (name === "menu") {
    // Vai sempre para o Home, independente de módulo aberto
    document.getElementById("viewHome").classList.add("active");
  } else if (name === "curso") {
    document.getElementById(State.currentModule ? "viewModule" : "viewHome").classList.add("active");
  } else if (name === "editor") {
    document.getElementById("viewEditor").classList.add("active");
    setTimeout(() => editorFree.refresh(), 30);
  } else if (name === "projetos") {
    document.getElementById("viewProjetos").classList.add("active");
  } else if (name === "banco") {
    document.getElementById("viewBanco").classList.add("active");
    setTimeout(() => editorBank.refresh(), 30);
  } else if (name === "exercicio") {
    document.getElementById("viewExercise").classList.add("active");
    setTimeout(() => editorExercise.refresh(), 30);
  } else if (name === "projeto-ativo") {
    document.getElementById("viewProject").classList.add("active");
    setTimeout(() => editorProject.refresh(), 30);
  } else if (name === "ranking") {
    document.getElementById("viewRanking").classList.add("active");
    loadLeaderboard();
  }
}

async function openModule(id) {
  if (!State._moduleDetails) State._moduleDetails = {};
  if (!State._moduleDetails[id]) {
    State._moduleDetails[id] = await apiGet(`/api/module/${id}`);
  }

  const module = State._moduleDetails[id];
  State.currentModule = module;

  renderModuleList();

  document.getElementById("bcModule").textContent = module.title;
  document.getElementById("lessonIcon").textContent = module.icon;
  document.getElementById("lessonTitle").textContent = module.title;
  document.getElementById("lessonDesc").textContent = module.description;
  document.getElementById("lessonContent").innerHTML = module.content;

  editorExample.setValue(module.code_example || "");

  document.getElementById("badgeEx").textContent = (module.exercises || []).length;
  document.getElementById("badgeCh").textContent = (module.challenges || []).length;

  const idx = State.modules.findIndex((mod) => mod.id === id);
  document.getElementById("btnPrevModule").style.display = idx > 0 ? "" : "none";
  document.getElementById("btnNextModule").style.display = idx < State.modules.length - 1 ? "" : "none";

  renderExerciseList(module.exercises || [], "exerciseList");
  renderExerciseList(module.challenges || [], "challengeList", true);

  switchTab("licao");
  setView("curso");
}

function navigateModule(delta) {
  if (!State.currentModule) return;
  const idx = State.modules.findIndex((m) => m.id === State.currentModule.id);
  const next = idx + delta;
  if (next >= 0 && next < State.modules.length) openModule(State.modules[next].id);
}

function switchTab(name) {
  State.currentTab = name;
  document.querySelectorAll(".tab-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === name));
  document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === `tab${capitalize(name)}`));
}

function capitalize(str) {
  return str.charAt(0).toUpperCase() + str.slice(1);
}

function renderExerciseList(items, containerId, isChallenge = false) {
  const container = document.getElementById(containerId);
  container.innerHTML = "";

  if (!items.length) {
    container.innerHTML = `<p style="color:var(--text-muted);text-align:center;padding:24px;">Nenhum ${isChallenge ? "desafio" : "exercicio"} neste modulo.</p>`;
    return;
  }

  items.forEach((item, idx) => {
    const done = State.completed.has(item.id);
    const card = document.createElement("div");
    card.className = `exercise-card${done ? " done" : ""}`;
    card.onclick = () => openExercise(item.id);

    card.innerHTML = `
      <div class="ec-number">${done ? '<i class="fa fa-check"></i>' : idx + 1}</div>
      <div class="ec-body">
        <div class="ec-title">${item.title}</div>
        <div class="ec-desc">${stripHtml(item.description).slice(0, 90)}...</div>
        <div class="ec-meta">
          <span class="difficulty ${item.difficulty}">${item.difficulty}</span>
          ${item.is_open ? '<span class="meta-pill">livre</span>' : ""}
        </div>
      </div>
      <i class="fa fa-chevron-right ec-arrow"></i>
    `;

    container.appendChild(card);
  });
}

function stripHtml(html) {
  const div = document.createElement("div");
  div.innerHTML = html || "";
  return div.textContent || "";
}

async function openExercise(exerciseId) {
  const module = State.currentModule;
  if (!module) return;

  const items = [...(module.exercises || []), ...(module.challenges || [])];
  const exercise = items.find((item) => item.id === exerciseId);
  if (!exercise) return;

  State.currentEx = exercise;
  State.currentExList = items;
  State.currentExIdx = items.indexOf(exercise);
  State.hintIndex = 0;
  State.attempts = 0;

  document.getElementById("bcExModule").textContent = module.title;
  document.getElementById("bcExTitle").textContent = exercise.title;
  document.getElementById("exTitle").textContent = exercise.title;
  document.getElementById("exDifficulty").innerHTML = `<span class="difficulty ${exercise.difficulty}">${exercise.difficulty}</span>`;
  document.getElementById("exDescription").innerHTML = exercise.description;
  document.getElementById("hintCount").textContent = (exercise.hints || []).length;

  editorExercise.setValue(exercise.starter_code || "");
  setOutput("exerciseOutput", '<span class="output-placeholder">Execute o codigo para ver a saida aqui...</span>');

  resetFeedback();
  document.getElementById("solutionBox").classList.add("hidden");
  document.getElementById("solutionCode").classList.add("hidden");

  document.getElementById("btnNextEx").style.display = State.currentExIdx < State.currentExList.length - 1 ? "" : "none";
  setView("exercicio");
}

function backToModule() {
  State.currentEx = null;
  setView("curso");
}

function nextExercise() {
  if (State.currentExIdx < State.currentExList.length - 1) {
    openExercise(State.currentExList[State.currentExIdx + 1].id);
  }
}

async function runExerciseCode() {
  const code = editorExercise.getValue();
  if (!code.trim()) return;

  setOutput("exerciseOutput", '<span class="loading"></span> Executando...');
  const result = await apiPost("/api/execute", {
    username: CurrentUser,
    context: "exercise",
    exercise_id: State.currentEx?.id,
    code,
  });
  displayOutput("exerciseOutput", result);
  await loadHistory();
}

async function checkSolution() {
  const code = editorExercise.getValue().trim();
  if (!code || !State.currentEx) return;

  State.attempts += 1;

  const checkBtn = document.querySelector(".btn-check");
  if (checkBtn) {
    checkBtn.disabled = true;
    checkBtn.innerHTML = '<span class="loading"></span> Verificando...';
  }

  try {
    const result = await apiPost("/api/check_exercise", {
      username: CurrentUser,
      code,
      exercise_id: State.currentEx.id,
    });

    showFeedback(result);

    if (result.results && result.results.length > 0) {
      displayOutput("exerciseOutput", {
        stdout: result.results[0].actual || "",
        stderr: result.results[0].stderr || "",
        success: result.results[0].passed,
      });
    }

    if (result.all_passed) {
      State.completed.add(State.currentEx.id);
      saveProgressLocal();
      showToast(`Exercicio concluido! +${result.points_added || 0} pontos`, "success");
    } else if (State.attempts >= 3) {
      document.getElementById("solutionBox").classList.remove("hidden");
    }

    if (result.profile) {
      State.profile = result.profile;
      renderUserPanel();
      updateProgressBar();
    }

    if (result.new_badges && result.new_badges.length > 0) {
      result.new_badges.forEach((nb) => {
        const meta = BADGE_MAP[nb.badge];
        const icon = meta?.icon || "🏅";
        showToast(`${icon} Nova conquista: ${nb.title || meta?.name || nb.badge}`, "success");
      });
    }

    renderModuleList();
    renderExerciseList(State.currentModule.exercises || [], "exerciseList");
    renderExerciseList(State.currentModule.challenges || [], "challengeList", true);
    await loadRanking();
    await loadHistory();
  } catch (err) {
    showToast(`Erro ao verificar: ${err.message}`, "error");
  } finally {
    if (checkBtn) {
      checkBtn.disabled = false;
      checkBtn.innerHTML = '<i class="fa fa-check"></i> Verificar';
    }
  }
}

function showFeedback(result) {
  const box = document.getElementById("feedbackBox");
  const header = document.getElementById("feedbackHeader");
  const body = document.getElementById("feedbackBody");

  box.classList.remove("hidden", "success", "error");

  if (result.all_passed) {
    box.classList.add("success");
    header.innerHTML = `<i class="fa fa-check-circle"></i> ${result.message}`;
    const tips = (result.suggestions || []).map((s) => `<li>${escHtml(s)}</li>`).join("");
    body.innerHTML = `
      <div>${result.explanation || "Excelente! Continue avancando."}</div>
      ${tips ? `<ul class="feedback-list">${tips}</ul>` : ""}
    `;
    return;
  }

  box.classList.add("error");
  header.innerHTML = `<i class="fa fa-times-circle"></i> ${result.message}`;

  let html = "";
  (result.results || []).forEach((row) => {
    if (row.passed) return;
    html += `
      <div class="feedback-test-row">
        <strong>Teste ${row.test}</strong>
        <div><span class="label-error">Saida atual:</span> <code>${escHtml((row.actual || "").trim() || "(vazio)")}</code></div>
        <div><span class="label-ok">Esperado:</span> <code>${escHtml((row.expected || "").trim() || "(vazio)")}</code></div>
        ${row.friendly_error ? `<div class="friendly-error">${escHtml(row.friendly_error)}</div>` : ""}
      </div>
    `;
  });

  if (!html) html = "Revise seu codigo e tente novamente.";

  const suggestions = (result.suggestions || []).map((s) => `<li>${escHtml(s)}</li>`).join("");
  body.innerHTML = html + (suggestions ? `<ul class="feedback-list">${suggestions}</ul>` : "");
}

function resetFeedback() {
  const box = document.getElementById("feedbackBox");
  box.classList.add("hidden");
  box.classList.remove("success", "error");
  document.getElementById("hintBox").classList.add("hidden");
}

async function getNextHint() {
  if (!State.currentEx) return;

  const hints = State.currentEx.hints || [];
  if (!hints.length) {
    showToast("Sem dicas disponiveis para este exercicio.", "error");
    return;
  }

  const hint = hints[State.hintIndex % hints.length];
  const hintBox = document.getElementById("hintBox");
  hintBox.classList.remove("hidden");
  hintBox.innerHTML = `<strong>Dica ${State.hintIndex + 1}/${hints.length}:</strong> ${hint}`;
  State.hintIndex = Math.min(State.hintIndex + 1, hints.length - 1);
}

function toggleSolution() {
  const box = document.getElementById("solutionCode");
  if (box.classList.contains("hidden")) {
    box.classList.remove("hidden");
    box.innerHTML = `<pre style="font-family:var(--font-code);font-size:13px;color:var(--accent-light)">${escHtml(State.currentEx?.solution || "")}</pre>`;
  } else {
    box.classList.add("hidden");
  }
}

function clearEditor() {
  editorExercise.setValue("");
  setOutput("exerciseOutput", '<span class="output-placeholder">Execute o codigo para ver a saida aqui...</span>');
  resetFeedback();
}

function resetStarterCode() {
  if (State.currentEx) editorExercise.setValue(State.currentEx.starter_code || "");
}

function loadExampleInEditor() {
  editorFree.setValue(editorExample.getValue());
  setView("editor");
}

async function runFreeCode() {
  const code = editorFree.getValue();
  if (!code.trim()) return;

  setOutput("freeOutput", '<span class="loading"></span> Executando...');
  const start = Date.now();

  const result = await apiPost("/api/execute", {
    username: CurrentUser,
    context: "free",
    code,
  });

  const elapsed = Date.now() - start;
  document.getElementById("execTime").textContent = `${elapsed}ms`;
  displayOutput("freeOutput", result);
  await loadHistory();
}

function clearFreeEditor() {
  editorFree.setValue("");
  setOutput("freeOutput", '<span class="output-placeholder">Pressione <strong>Executar</strong> ou <kbd>F5</kbd> para rodar o codigo...</span>');
  document.getElementById("execTime").textContent = "";
}

const TEMPLATES = {
  hello: `print("Hello, World!")`,
  loop: `for i in range(1, 6):\n    print(i)`,
  lista: `nums = [1, 5, 2, 9]\nprint(sorted(nums))`,
  funcao: `def saudacao(nome):\n    return f"Ola, {nome}!"\n\nprint(saudacao("Hélio"))`,
  classe: `class Pessoa:\n    def __init__(self, nome):\n        self.nome = nome`,
  sort: `dados = [{"nome": "Ana", "idade": 30}, {"nome": "Beto", "idade": 25}]\nprint(sorted(dados, key=lambda x: x["idade"]))`,
  comprehension: `quadrados = [x * x for x in range(10)]\nprint(quadrados)`,
  json: `import json\ndados = {"curso": "Python"}\nprint(json.dumps(dados))`,
};

function loadTemplate() {
  const sel = document.getElementById("codeTemplate");
  if (sel.value && TEMPLATES[sel.value]) {
    editorFree.setValue(TEMPLATES[sel.value]);
    sel.value = "";
  }
}

function renderProjectGrid() {
  const grid = document.getElementById("projectGrid");
  grid.innerHTML = "";

  State.projects.forEach((project) => {
    const card = document.createElement("div");
    card.className = "project-card";
    card.onclick = () => openProject(project.id);
    card.innerHTML = `
      <div class="pc-icon">${project.icon}</div>
      <div class="pc-title">${project.title}</div>
      <div class="pc-desc">${project.description}</div>
      <div class="pc-meta">
        <span class="meta-badge">${project.difficulty}</span>
        <span class="meta-badge badge-time"><i class="fa fa-clock"></i> ${project.estimated_time}</span>
      </div>
    `;
    grid.appendChild(card);
  });
}

function openProject(id) {
  const project = State.projects.find((p) => p.id === id);
  if (!project) return;

  State.currentProject = project;

  document.getElementById("bcProjectTitle").textContent = project.title;
  document.getElementById("projIcon").textContent = project.icon;
  document.getElementById("projTitle").textContent = project.title;
  document.getElementById("projDesc").textContent = project.description;
  document.getElementById("projDifficulty").textContent = project.difficulty;
  document.getElementById("projTime").innerHTML = `<i class="fa fa-clock"></i> ${project.estimated_time}`;

  const stepsEl = document.getElementById("projSteps");
  stepsEl.innerHTML = "";
  (project.steps || []).forEach((step) => {
    const li = document.createElement("li");
    li.textContent = step;
    stepsEl.appendChild(li);
  });

  editorProject.setValue(project.starter_code || "");
  setOutput("projectOutput", '<span class="output-placeholder">Execute o codigo do projeto para ver a saida...</span>');
  setView("projeto-ativo");
}

async function runProjectCode() {
  const code = editorProject.getValue();
  if (!code.trim()) return;

  setOutput("projectOutput", '<span class="loading"></span> Executando...');
  const result = await apiPost("/api/execute", {
    username: CurrentUser,
    context: "project",
    code,
  });
  displayOutput("projectOutput", result);
  await loadHistory();
}

function resetProjectCode() {
  if (State.currentProject) editorProject.setValue(State.currentProject.starter_code || "");
}

function setOutput(elId, html) {
  const el = document.getElementById(elId);
  if (el) el.innerHTML = html;
}

function displayOutput(elId, result) {
  const el = document.getElementById(elId);
  if (!el) return;

  let html = "";
  if (result.stderr && result.stderr.trim()) {
    html += `<div class="out-error-banner"><i class="fa fa-exclamation-circle"></i> Erro</div>`;
    html += `<span class="out-stderr">${escHtml(result.stderr)}</span>`;
    if (result.friendly_error) {
      html += `<div class="friendly-error">${escHtml(result.friendly_error)}</div>`;
    }
  }
  if (result.stdout && result.stdout.trim()) {
    html += `<span class="out-stdout">${escHtml(result.stdout)}</span>`;
  }

  if (!html) {
    html = result.success
      ? '<span style="color:var(--success)"><i class="fa fa-check"></i> Codigo executado (sem saida)</span>'
      : '<span class="out-stderr">Nenhuma saida produzida.</span>';
  }

  el.innerHTML = html;
}

function clearOutput(elId) {
  const map = {
    exerciseOutput: '<span class="output-placeholder">Execute o codigo para ver a saida aqui...</span>',
    freeOutput: '<span class="output-placeholder">Pressione <strong>Executar</strong> ou <kbd>F5</kbd> para rodar o codigo...</span>',
    projectOutput: '<span class="output-placeholder">Execute o codigo do projeto para ver a saida...</span>',
    bankOutput: '<span class="output-placeholder">Execute para testar e depois clique em Corrigir.</span>',
  };
  setOutput(elId, map[elId] || "");
  const execTime = document.getElementById("execTime");
  if (execTime) execTime.textContent = "";
}

function renderHomeModules() {
  const container = document.getElementById("homeModules");
  if (!container) return;

  container.innerHTML = "";
  State.modules.forEach((mod) => {
    const done = isModuleDone(mod.id);
    const card = document.createElement("div");
    card.className = `home-module-card${done ? " completed" : ""}`;
    card.onclick = () => openModule(mod.id);
    card.innerHTML = `
      <div class="hmc-top">
        <span class="hmc-icon">${mod.icon}</span>
        <span class="hmc-id">Modulo ${mod.id}</span>
      </div>
      <div class="hmc-title">${mod.title}</div>
      <div class="hmc-desc">${mod.description}</div>
      <div class="hmc-meta">
        <span class="meta-pill${done ? " done" : ""}">${done ? "Concluido" : `${mod.num_exercises} exercicios`}</span>
      </div>
    `;
    container.appendChild(card);
  });
}

function startFirstModule() {
  if (State.modules.length > 0) openModule(State.modules[0].id);
}

function saveProgressLocal() {
  const key = `pt_completed_${(CurrentUser || "anon").toLowerCase()}`;
  localStorage.setItem(key, JSON.stringify([...State.completed]));
}

function loadProgressLocal() {
  try {
    const key = `pt_completed_${(CurrentUser || "anon").toLowerCase()}`;
    const saved = localStorage.getItem(key);
    if (saved) State.completed = new Set(JSON.parse(saved));
    else State.completed = new Set();
  } catch (_) {
    State.completed = new Set();
  }
}

function updateProgressBar() {
  let total = 0;
  State.modules.forEach((mod) => {
    total += mod.num_exercises + mod.num_challenges;
  });
  if (!total) return;

  const done = State.completed.size;
  const pct = Math.round((done / total) * 100);

  const fill = document.getElementById("progressFill");
  const pctEl = document.getElementById("progressPct");
  if (fill) fill.style.width = `${pct}%`;
  if (pctEl) pctEl.textContent = `${pct}%`;
}

function showToast(msg, type = "") {
  const toast = document.getElementById("toast");
  if (!toast) return;

  toast.className = `toast${type ? " " + type : ""}`;
  toast.textContent = msg;
  toast.classList.remove("hidden");

  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.add("hidden"), 3200);
}

function escHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

/* ═══════════════════════════════════════════════════════════════
   LEADERBOARD
   ═══════════════════════════════════════════════════════════════ */

async function loadLeaderboard() {
  const podiumEl   = document.getElementById("podiumWrap");
  const lbEl       = document.getElementById("leaderboardWrap");
  const emptyEl    = document.getElementById("rankingEmptyMsg");
  if (!podiumEl) return;

  podiumEl.innerHTML = '<div class="podium-loading"><i class="fa fa-spinner fa-spin"></i> Carregando...</div>';
  if (lbEl) lbEl.innerHTML = "";
  if (emptyEl) emptyEl.classList.add("hidden");

  try {
    const data = await apiGet("/api/leaderboard?limit=50");
    if (!data || data.length === 0) {
      podiumEl.innerHTML = "";
      if (emptyEl) emptyEl.classList.remove("hidden");
      return;
    }
    renderPodium(podiumEl, data.slice(0, 3));
    if (lbEl) renderLeaderboardTable(lbEl, data);
  } catch (err) {
    podiumEl.innerHTML = `<div class="podium-loading" style="color:var(--error)">Erro ao carregar ranking.</div>`;
  }
}

function renderPodium(container, top3) {
  // Ordem visual: 2º, 1º, 3º (pódio clássico)
  const order  = [top3[1], top3[0], top3[2]].filter(Boolean);
  const classes = top3[1] ? ["p2","p1","p3"] : ["p1"];
  const medals  = ["🥈","🥇","🥉"];
  const baseNums = ["2","1","3"];

  const slots = order.map((user, vi) => {
    const cls  = classes[vi];
    const medal = medals[vi];
    const base  = baseNums[vi];
    const color = avatarColor(user.username);
    const letter = avatarLetter(user.display_name);
    const badgeIcons = (user.badges || []).slice(0, 3)
      .map((b) => BADGE_MAP[b.badge]?.icon || "🏅").join("");

    return `
      <div class="podium-slot ${cls}" onclick="openProfileModal('${escHtml(user.username)}')">
        <div class="podium-medal">${medal}</div>
        <div class="podium-avatar" style="background:${color}">${escHtml(letter)}</div>
        <div class="podium-name">${escHtml(user.display_name)}</div>
        <div class="podium-points">${user.points} pts</div>
        <div class="podium-level">Nv.${user.level} · ${getLevelTitle(user.level)}</div>
        ${badgeIcons ? `<div style="font-size:14px;line-height:1">${badgeIcons}</div>` : ""}
        <div class="podium-base">${escHtml(base)}</div>
      </div>`;
  });

  container.innerHTML = `<div style="display:flex;justify-content:center;align-items:flex-end;gap:12px;width:100%">${slots.join("")}</div>`;
}

function renderLeaderboardTable(container, data) {
  if (!data.length) { container.innerHTML = ""; return; }

  const rows = data.map((user, idx) => {
    const pos     = idx + 1;
    const isMe    = user.username === CurrentUser;
    const color   = avatarColor(user.username);
    const letter  = avatarLetter(user.display_name);
    const rankCls = pos === 1 ? "top1" : pos === 2 ? "top2" : pos === 3 ? "top3" : "";

    // XP progress dentro do nível atual
    const levelBase  = (user.level - 1) * 120;
    const levelNext  = user.level * 120;
    const xpPct      = Math.min(100, Math.round(((user.points - levelBase) / (levelNext - levelBase)) * 100));

    // Badges mini (máx 4 ícones + contador)
    const earned     = user.badges || [];
    const show       = earned.slice(0, 4);
    const extra      = earned.length - show.length;
    const badgeHtml  = show.map((b) => {
      const meta = BADGE_MAP[b.badge];
      return meta ? `<span class="lb-badge-icon" title="${escHtml(meta.name)}">${meta.icon}</span>` : "";
    }).join("") + (extra > 0 ? `<span class="lb-badge-more">+${extra}</span>` : "");

    return `
      <div class="leaderboard-row${isMe ? " lb-mine" : ""}"
           onclick="openProfileModal('${escHtml(user.username)}')">
        <div class="lb-rank ${rankCls}">${pos <= 3 ? ["🥇","🥈","🥉"][pos-1] : pos}</div>
        <div class="lb-avatar" style="background:${color}">${escHtml(letter)}</div>
        <div class="lb-info">
          <div class="lb-display-name">
            ${escHtml(user.display_name)}
            ${isMe ? '<span class="lb-you-tag">Você</span>' : ""}
          </div>
          <div class="lb-username-sub">@${escHtml(user.username)} · ${escHtml(getLevelTitle(user.level))}</div>
        </div>
        <div class="lb-badges-mini">${badgeHtml}</div>
        <div class="lb-pts-wrap">
          <div class="lb-pts">${user.points} pts</div>
          <div class="lb-xp-mini"><div class="lb-xp-mini-fill" style="width:${xpPct}%"></div></div>
        </div>
      </div>`;
  });

  container.innerHTML = rows.join("");
}

/* ═══════════════════════════════════════════════════════════════
   PROFILE MODAL
   ═══════════════════════════════════════════════════════════════ */

async function openProfileModal(username) {
  const overlay = document.getElementById("profileModal");
  const content = document.getElementById("profileModalContent");
  if (!overlay || !content) return;

  overlay.classList.remove("hidden");
  content.innerHTML = `<div style="text-align:center;padding:40px;color:var(--text-secondary)">
    <i class="fa fa-spinner fa-spin" style="font-size:24px"></i>
  </div>`;

  try {
    const profile = await apiGet(`/api/profile?username=${encodeURIComponent(username)}`);
    content.innerHTML = buildProfileHTML(profile);
  } catch (err) {
    content.innerHTML = `<div style="text-align:center;padding:24px;color:var(--error)">
      Não foi possível carregar o perfil.
    </div>`;
  }
}

function closeProfileModal(event) {
  if (event && event.target !== document.getElementById("profileModal")) return;
  document.getElementById("profileModal")?.classList.add("hidden");
}

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") document.getElementById("profileModal")?.classList.add("hidden");
});

function buildProfileHTML(p) {
  const color  = avatarColor(p.username);
  const letter = avatarLetter(p.display_name || p.username);
  const lvl    = p.level || 1;
  const pts    = p.points || 0;
  const earned = new Set((p.badges || []).map((b) => b.badge));

  // XP bar
  const lvlBase = (lvl - 1) * 120;
  const lvlNext = lvl * 120;
  const xpPct   = pts < lvlNext
    ? Math.min(100, Math.round(((pts - lvlBase) / (lvlNext - lvlBase)) * 100))
    : 100;
  const ptsLeft = Math.max(0, lvlNext - pts);

  // Taglines por nível
  const taglines = [
    "","Cada linha de código é um passo em frente. Continue!",
    "Você já está além dos iniciantes — só não pare!",
    "A prática constante separa os bons dos ótimos.",
    "Você pensa como um desenvolvedor. Impressionante!",
    "Poucas pessoas chegam até aqui. Você é um deles.",
    "Seu código fala por você. Continue evoluindo.",
    "Expert de verdade. A comunidade te admira!",
    "Mestre do Python — ensine alguém agora! 🎓",
    "Uma lenda viva da plataforma. 🐍",
    "Você transcendeu. Deus do Python! 🌟",
  ];
  const tagline = taglines[Math.min(lvl, taglines.length - 1)];

  // Badge grid
  const badgeCardsHTML = BADGE_CATALOG.map((meta) => {
    const isEarned = earned.has(meta.id);
    const earnedData = (p.badges || []).find((b) => b.badge === meta.id);
    const dateStr = earnedData
      ? new Date(earnedData.earned_at).toLocaleDateString("pt-BR")
      : "";
    return `
      <div class="badge-card ${isEarned ? "earned rarity-" + meta.rarity : "locked"}"
           title="${escHtml(isEarned ? meta.desc + (dateStr ? " (" + dateStr + ")" : "") : "🔒 " + meta.tip)}">
        <div class="badge-card-icon">${isEarned ? meta.icon : "🔒"}</div>
        <div class="badge-card-name">${escHtml(meta.name)}</div>
        <div class="badge-card-tip">${escHtml(isEarned ? meta.desc : meta.tip)}</div>
      </div>`;
  }).join("");

  return `
    <div class="profile-header">
      <div class="profile-avatar-xl" style="background:${color}">${escHtml(letter)}</div>
      <div class="profile-header-info">
        <div class="profile-display-name">${escHtml(p.display_name || p.username)}</div>
        <div class="profile-username-tag">@${escHtml(p.username)}</div>
        <div class="profile-level-badge">
          <i class="fa fa-star" style="font-size:10px"></i>
          Nível ${lvl} — ${escHtml(getLevelTitle(lvl))}
        </div>
      </div>
    </div>

    <div class="profile-stats">
      <div class="profile-stat-card">
        <div class="profile-stat-number" style="color:var(--accent)">${pts}</div>
        <div class="profile-stat-label">Pontos</div>
      </div>
      <div class="profile-stat-card">
        <div class="profile-stat-number">${p.completed_exercises || 0}</div>
        <div class="profile-stat-label">Exercícios</div>
      </div>
      <div class="profile-stat-card">
        <div class="profile-stat-number" style="color:var(--yellow)">${earned.size}</div>
        <div class="profile-stat-label">Conquistas</div>
      </div>
    </div>

    <div class="profile-xp-section">
      <div class="profile-xp-label">
        <span>XP para o próximo nível</span>
        <span>${pts} / ${lvlNext} pts ${ptsLeft > 0 ? "(faltam " + ptsLeft + " pts)" : "✓"}</span>
      </div>
      <div class="profile-xp-bar">
        <div class="profile-xp-fill" style="width:${xpPct}%"></div>
      </div>
    </div>

    <div class="profile-badges-section">
      <h4><i class="fa fa-medal" style="color:var(--yellow);margin-right:5px"></i>
        Conquistas (${earned.size}/${BADGE_CATALOG.length})
      </h4>
      <div class="profile-badges-grid">${badgeCardsHTML}</div>
    </div>

    ${tagline ? `<div class="profile-tagline">"${escHtml(tagline)}"</div>` : ""}
  `;
}
