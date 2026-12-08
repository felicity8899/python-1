/* PySprint Frontend Controller */

const state = {
  mode: "studyplan", // 'studyplan' | 'sprint' | 'dataframe' | 'cookbook'
  studyplanMeta: null,
  weeks: [],
  days: [],
  dfCategories: [],
  problems: [],
  cookbook: [],
  progress: { solved: {}, drafts: {}, bookmarks: [], notes: {} },
  activeProblemId: null,
  activeCookbookId: null,
  filter: "all",
  search: "",
  collapsedGroups: new Set(),
  draftTimer: null,
  timerSeconds: 25 * 60,
  timerRunning: false,
  timerInterval: null,
};

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

async function apiFetch(path, options = {}) {
  const url = path.startsWith("/") ? path.slice(1) : path;
  const method = (options.method || "GET").toUpperCase();
  const fullUrl = new URL(url, window.location.href).href;
  const resp = await fetch(url, {
    credentials: "same-origin",
    ...options,
  });
  const text = await resp.text();
  if (!text) {
    throw new Error(
      `${method} ${fullUrl} -> HTTP ${resp.status} 空响应（未到达 Python 后端）。\n` +
      `排查步骤（GitHub Codespaces 常见原因）：\n` +
      `1. 在 VS Code 底部「Ports / 端口」面板右键 8000 端口 -> Port Visibility -> 设为 Public；\n` +
      `2. 确保用「Open in Browser」独立浏览器标签页打开，不要用内置 Simple Browser；\n` +
      `3. 确认 Codespace 终端里 python3 run.py 仍在运行。`
    );
  }
  let data;
  try {
    data = JSON.parse(text);
  } catch {
    const preview = text.trim().slice(0, 160);
    throw new Error(
      `${method} ${fullUrl} -> HTTP ${resp.status} 返回了非 JSON 内容：${preview}`
    );
  }
  if (!resp.ok) {
    throw new Error(data?.detail || `${method} ${fullUrl} -> HTTP ${resp.status} 请求失败`);
  }
  return data;
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderInlineMarkdown(text) {
  let html = escapeHtml(text);
  html = html.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/`([^`]+)`/g, "<code>$1</code>");
  return html;
}

function renderDfTable(preview, title = "") {
  if (!preview || !preview.columns) return "";
  const head = preview.columns.map((c) => `<th>${escapeHtml(c)}</th>`).join("");
  const body = preview.rows
    .map((row) => {
      const cells = row
        .map((cell) =>
          cell === null || cell === undefined
            ? `<td><span class="null-val">None</span></td>`
            : `<td>${escapeHtml(cell)}</td>`
        )
        .join("");
      return `<tr>${cells}</tr>`;
    })
    .join("");
  const shapeText = preview.shape ? `${preview.shape[0]}×${preview.shape[1]}` : "";
  return `
    <div class="df-table-wrap">
      ${title ? `<div class="df-table-title"><span>${escapeHtml(title)}</span><span class="muted mono">${shapeText}</span></div>` : ""}
      <div class="df-table-scroll">
        <table class="df-table">
          <thead><tr>${head}</tr></thead>
          <tbody>${body}</tbody>
        </table>
      </div>
    </div>
  `;
}

function updateGutter(textareaEl, gutterEl) {
  const lines = textareaEl.value.split("\n").length;
  let nums = "";
  for (let i = 1; i <= lines; i++) {
    nums += i + (i < lines ? "\n" : "");
  }
  gutterEl.textContent = nums;
  gutterEl.scrollTop = textareaEl.scrollTop;
}

function attachCodeEditorBehavior(textareaEl, gutterEl, onRun, onChange) {
  textareaEl.addEventListener("input", () => {
    updateGutter(textareaEl, gutterEl);
    if (onChange) onChange();
  });

  textareaEl.addEventListener("scroll", () => {
    gutterEl.scrollTop = textareaEl.scrollTop;
  });

  textareaEl.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      onRun();
      return;
    }
    if (e.key === "Tab") {
      e.preventDefault();
      const start = textareaEl.selectionStart;
      const end = textareaEl.selectionEnd;
      const val = textareaEl.value;
      textareaEl.value = val.slice(0, start) + "    " + val.slice(end);
      textareaEl.selectionStart = textareaEl.selectionEnd = start + 4;
      updateGutter(textareaEl, gutterEl);
      if (onChange) onChange();
    } else if (e.key === "Enter") {
      const start = textareaEl.selectionStart;
      const lineStart = textareaEl.value.lastIndexOf("\n", start - 1) + 1;
      const curLine = textareaEl.value.slice(lineStart, start);
      const match = curLine.match(/^(\s*)/);
      let indent = match ? match[1] : "";
      if (curLine.trimEnd().endsWith(":")) {
        indent += "    ";
      }
      e.preventDefault();
      const end = textareaEl.selectionEnd;
      textareaEl.value =
        textareaEl.value.slice(0, start) + "\n" + indent + textareaEl.value.slice(end);
      textareaEl.selectionStart = textareaEl.selectionEnd = start + 1 + indent.length;
      updateGutter(textareaEl, gutterEl);
      if (onChange) onChange();
    }
  });
}

/* ==================== PROGRESS & COUNTERS ==================== */
function updateProgressUI() {
  const solvedMap = state.progress.solved || {};
  const studyProbs = state.problems.filter((p) => p.track === "studyplan");
  const sprintProbs = state.problems.filter((p) => p.track === "sprint");
  const dfProbs = state.problems.filter((p) => p.track === "dataframe");

  const studyDone = studyProbs.filter((p) => solvedMap[p.id]?.solved).length;
  const sprintDone = sprintProbs.filter((p) => solvedMap[p.id]?.solved).length;
  const dfDone = dfProbs.filter((p) => solvedMap[p.id]?.solved).length;
  const totalDone = studyDone + sprintDone + dfDone;
  const totalCount = state.problems.length || 1;
  const pct = Math.round((totalDone / totalCount) * 100);

  if ($("#badge-studyplan")) $("#badge-studyplan").textContent = `${studyDone}/${studyProbs.length}`;
  $("#badge-sprint").textContent = `${sprintDone}/${sprintProbs.length}`;
  $("#badge-dataframe").textContent = `${dfDone}/${dfProbs.length}`;
  $("#overall-label").textContent = `${totalDone} / ${totalCount} 已掌握`;
  $("#overall-pct").textContent = `${pct}%`;
  $("#overall-bar").style.width = `${pct}%`;
}

/* ==================== SIDEBAR LIST ==================== */
function getFilteredProblems() {
  const track = state.mode === "dataframe" ? "dataframe" : state.mode === "sprint" ? "sprint" : "studyplan";
  const q = state.search.trim().toLowerCase();
  const solvedMap = state.progress.solved || {};
  const bms = new Set(state.progress.bookmarks || []);

  return state.problems.filter((p) => {
    if (p.track !== track) return false;
    const isSolved = Boolean(solvedMap[p.id]?.solved);
    if (state.filter === "solved" && !isSolved) return false;
    if (state.filter === "unsolved" && isSolved) return false;
    if (state.filter === "bookmarked" && !bms.has(p.id)) return false;
    if (state.filter === "bonus" && !p.is_bonus) return false;
    if (q) {
      const weekStr = p.week ? `week ${p.week} w${p.week}` : "";
      const hay = `${p.title} ${p.title_zh} ${p.source} ${(p.tags || []).join(" ")} ${p.category} ${weekStr} ${p.is_bonus ? "bonus" : ""}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
}

function renderSidebar() {
  const container = $("#curriculum-list");
  const filtered = getFilteredProblems();
  const solvedMap = state.progress.solved || {};

  if (!filtered.length) {
    container.innerHTML = `<div class="muted small" style="padding:16px;text-align:center;">没有匹配的题目</div>`;
    return;
  }

  let groups = [];
  if (state.mode === "studyplan") {
    groups = state.weeks.map((w) => ({
      key: `week-${w.week}`,
      label: w.title_zh,
      allInGroup: state.problems.filter((p) => p.track === "studyplan" && p.week === w.week),
      items: filtered.filter((p) => p.week === w.week),
    }));
  } else if (state.mode === "sprint") {
    groups = state.days.map((d) => ({
      key: `day-${d.day}`,
      label: d.title_zh,
      allInGroup: state.problems.filter((p) => p.track === "sprint" && p.day === d.day),
      items: filtered.filter((p) => p.day === d.day),
    }));
  } else {
    groups = state.dfCategories.map((c) => ({
      key: `df-${c.id}`,
      label: c.name_zh,
      allInGroup: state.problems.filter((p) => p.track === "dataframe" && p.category === c.id),
      items: filtered.filter((p) => p.category === c.id),
    }));
  }

  container.innerHTML = groups
    .filter((g) => g.items.length > 0)
    .map((g) => {
      const done = g.allInGroup.filter((p) => solvedMap[p.id]?.solved).length;
      const total = g.allInGroup.length;
      const collapsed = state.collapsedGroups.has(g.key);
      const itemsHtml = g.items
        .map((p) => {
          const isSolved = Boolean(solvedMap[p.id]?.solved);
          const isActive = p.id === state.activeProblemId;
          const bonusHtml = p.is_bonus ? `<span class="sidebar-bonus-pill">Bonus</span>` : "";
          return `
            <div class="prob-item ${isActive ? "active" : ""}" data-id="${p.id}">
              <div class="prob-item-left">
                <span class="check-icon ${isSolved ? "solved" : ""}" data-check-id="${p.id}" title="点击标记/取消已做过">✓</span>
                <div class="prob-item-text">
                  <span class="prob-item-title">${escapeHtml(p.title)}${bonusHtml}</span>
                  <span class="prob-item-zh">${escapeHtml(p.title_zh)}</span>
                </div>
              </div>
              <span class="diff-dot diff-${p.difficulty}">${p.difficulty[0]}</span>
            </div>
          `;
        })
        .join("");

      return `
        <div class="group-block">
          <div class="group-header" data-group="${g.key}">
            <span>${escapeHtml(g.label)}</span>
            <span class="group-progress ${done === total && total > 0 ? "done" : ""}">${done}/${total}</span>
          </div>
          <div class="group-items ${collapsed ? "hidden" : ""}">${itemsHtml}</div>
        </div>
      `;
    })
    .join("");

  container.querySelectorAll(".group-header").forEach((el) => {
    el.addEventListener("click", () => {
      const k = el.dataset.group;
      if (state.collapsedGroups.has(k)) state.collapsedGroups.delete(k);
      else state.collapsedGroups.add(k);
      renderSidebar();
    });
  });

  container.querySelectorAll(".check-icon").forEach((el) => {
    el.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleSolved(el.dataset.checkId);
    });
  });

  container.querySelectorAll(".prob-item").forEach((el) => {
    el.addEventListener("click", () => {
      selectProblem(el.dataset.id);
      $("#sidebar").classList.remove("open");
    });
  });
}

/* ==================== PROBLEM RENDERING ==================== */
function selectProblem(problemId) {
  const p = state.problems.find((x) => x.id === problemId);
  if (!p) return;
  state.activeProblemId = p.id;

  const solved = Boolean((state.progress.solved || {})[p.id]?.solved);
  const bookmarked = (state.progress.bookmarks || []).includes(p.id);

  $("#prob-title").textContent = p.title;
  $("#prob-subtitle").textContent = p.title_zh;
  const diffEl = $("#prob-diff");
  diffEl.textContent = p.difficulty;
  diffEl.className = `diff-badge ${p.difficulty}`;
  $("#prob-bonus").classList.toggle("hidden", !p.is_bonus);
  $("#prob-source").textContent = p.source || "";
  $("#prob-time").textContent = `~${p.estimated_mins || 15} min`;

  const lcLink = $("#prob-lc-link");
  if (p.leetcode_url) {
    lcLink.href = p.leetcode_url;
    lcLink.classList.remove("hidden");
  } else {
    lcLink.classList.add("hidden");
  }

  const videoLink = $("#prob-video-link");
  if (p.video_url) {
    videoLink.href = p.video_url;
    videoLink.classList.remove("hidden");
  } else {
    videoLink.classList.add("hidden");
  }

  const statusEl = $("#prob-status");
  statusEl.textContent = solved ? "已通过 ✓" : "待练习";
  statusEl.className = `status-pill status-toggle ${solved ? "solved" : ""}`;

  const bmBtn = $("#bookmark-btn");
  bmBtn.textContent = bookmarked ? "★" : "☆";
  bmBtn.classList.toggle("bookmarked", bookmarked);

  $("#prob-tags").innerHTML = (p.tags || [])
    .map((t) => `<span class="tag-chip">${escapeHtml(t)}</span>`)
    .join("");

  // Week / Day banner
  const dayBanner = $("#day-banner");
  if (p.track === "studyplan" && p.week) {
    const weekMeta = state.weeks.find((w) => w.week === p.week);
    if (weekMeta) {
      dayBanner.classList.remove("hidden");
      const resHtml = (weekMeta.resources || []).length
        ? `<div class="resource-links-row"><span class="muted small">本周推荐资源：</span>${weekMeta.resources
            .map(
              (r) =>
                `<a class="resource-chip" href="${escapeHtml(r.url)}" target="_blank" rel="noopener noreferrer">▶ ${escapeHtml(r.title)} ↗</a>`
            )
            .join("")}</div>`
        : "";
      dayBanner.innerHTML = `
        <div class="day-banner-title">${escapeHtml(weekMeta.title_zh)} — ${escapeHtml(weekMeta.title)}</div>
        <div class="muted">${escapeHtml(weekMeta.focus)}</div>
        ${resHtml}
      `;
    } else {
      dayBanner.classList.add("hidden");
    }
  } else if (p.track === "sprint" && p.day) {
    const dayMeta = state.days.find((d) => d.day === p.day);
    if (dayMeta) {
      dayBanner.classList.remove("hidden");
      dayBanner.innerHTML = `
        <div class="day-banner-title">${escapeHtml(dayMeta.title_zh)} — ${escapeHtml(dayMeta.title)}</div>
        <div class="muted">${escapeHtml(dayMeta.trend_note)}</div>
      `;
    } else {
      dayBanner.classList.add("hidden");
    }
  } else {
    dayBanner.classList.add("hidden");
  }

  $("#prob-desc").innerHTML = renderInlineMarkdown(p.description);

  // Examples
  const exEl = $("#prob-examples");
  if (p.examples && p.examples.length) {
    exEl.innerHTML = p.examples
      .map(
        (ex, i) => `
        <div class="example-card">
          <div><strong>示例 ${i + 1}：</strong></div>
          <div><span class="muted">Input:</span> <code>${escapeHtml(ex.input)}</code></div>
          <div><span class="muted">Output:</span> <code>${escapeHtml(ex.output)}</code></div>
          ${ex.explanation ? `<div class="muted">${escapeHtml(ex.explanation)}</div>` : ""}
        </div>
      `
      )
      .join("");
  } else {
    exEl.innerHTML = "";
  }

  // DataFrame sample input/output tables
  const dfTablesEl = $("#prob-df-tables");
  if (p.sample_tables) {
    const inputHtml = Object.entries(p.sample_tables.inputs || {})
      .map(([name, tbl]) => renderDfTable(tbl, `输入表: ${name}`))
      .join("");
    const expHtml = p.sample_tables.expected
      ? renderDfTable(p.sample_tables.expected, "预期输出表 (Expected Output)")
      : "";
    dfTablesEl.innerHTML = inputHtml + expHtml;
  } else {
    dfTablesEl.innerHTML = "";
  }

  // Hints & Complexity
  $("#prob-hints").innerHTML = (p.hints || [])
    .map(
      (h, i) => `
      <details class="hint-item">
        <summary>提示 ${i + 1}（点击展开）</summary>
        <p>${renderInlineMarkdown(h)}</p>
      </details>
    `
    )
    .join("");

  const cmp = p.complexity || {};
  if (p.track === "dataframe") {
    $("#prob-complexity").innerHTML = `
      <div class="kv-row"><span class="kv-label">核心写法</span><span class="kv-val">${escapeHtml(cmp.pattern || "-")}</span></div>
      <div class="kv-row" style="margin-top:8px;"><span class="kv-label">面试避坑</span><span>${renderInlineMarkdown(cmp.pitfall || "-")}</span></div>
    `;
  } else {
    $("#prob-complexity").innerHTML = `
      <div class="kv-row"><span class="kv-label">时间复杂度</span><span class="kv-val">${escapeHtml(cmp.time || "-")}</span></div>
      <div class="kv-row" style="margin-top:6px;"><span class="kv-label">空间复杂度</span><span class="kv-val">${escapeHtml(cmp.space || "-")}</span></div>
      <div class="kv-row" style="margin-top:8px;"><span class="kv-label">面试追问</span><span>${renderInlineMarkdown(cmp.notes || "-")}</span></div>
    `;
  }

  // Solution & Notes
  $("#prob-solution-code").textContent = p.solution_code || "";
  $("#note-textarea").value = (state.progress.notes || {})[p.id] || "";
  $("#note-saved-msg").textContent = "";

  // Code Editor (load saved draft or starter)
  const draft = (state.progress.drafts || {})[p.id];
  const editor = $("#code-editor");
  editor.value = draft !== undefined ? draft : p.starter_code || "";
  $("#draft-status").textContent = draft !== undefined ? "已加载草稿" : "";
  updateGutter(editor, $("#editor-gutter"));

  // Reset console
  $("#run-summary").textContent = `共 ${p.test_count || 1} 个测试用例 · 按 Ctrl+Enter 运行`;
  $("#run-summary").className = "run-summary";
  $("#console-output").innerHTML = `<div class="empty-console">点击「运行测试」验证你的代码。</div>`;

  renderSidebar();
}

/* ==================== RUN TESTS ==================== */
async function runCurrentProblem() {
  if (!state.activeProblemId) return;
  const runBtn = $("#run-btn");
  const code = $("#code-editor").value;
  runBtn.disabled = true;
  runBtn.textContent = "运行中...";
  $("#run-summary").textContent = "正在执行测试...";
  $("#run-summary").className = "run-summary";

  try {
    const data = await apiFetch("/api/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ problem_id: state.activeProblemId, code, save_progress_flag: true }),
    });
    if (data.progress) {
      state.progress = data.progress;
      updateProgressUI();
      renderSidebar();
      const statusEl = $("#prob-status");
      const isSolved = Boolean(state.progress.solved[state.activeProblemId]?.solved);
      statusEl.textContent = isSolved ? "已通过 ✓" : "待练习";
      statusEl.className = `status-pill ${isSolved ? "solved" : ""}`;
    }
    renderTestResults(data);
  } catch (err) {
    $("#run-summary").textContent = "请求失败";
    $("#run-summary").className = "run-summary fail";
    $("#console-output").innerHTML = `<div class="error-box">${escapeHtml(err.message)}</div>`;
  } finally {
    runBtn.disabled = false;
    runBtn.textContent = "▶ 运行测试 (Ctrl+Enter)";
  }
}

function renderTestResults(data) {
  const out = $("#console-output");
  const summary = $("#run-summary");
  let html = "";

  if (!data.ok && data.error) {
    summary.textContent = `语法或运行错误 (${data.elapsed_ms} ms)`;
    summary.className = "run-summary fail";
    html += `<div class="error-box">${escapeHtml(data.error)}</div>`;
    if (data.stdout) {
      html += `<div class="stdout-box">${escapeHtml(data.stdout)}</div>`;
    }
    out.innerHTML = html;
    return;
  }

  const allOk = data.passed === data.total && data.total > 0;
  summary.textContent = allOk
    ? `全部通过 ${data.passed}/${data.total} 用例 · ${data.elapsed_ms} ms`
    : `通过 ${data.passed}/${data.total} 用例 · ${data.elapsed_ms} ms`;
  summary.className = `run-summary ${allOk ? "pass" : "fail"}`;

  if (data.stdout && data.stdout.trim()) {
    html += `<div class="stdout-box"><strong>Stdout:</strong>\n${escapeHtml(data.stdout)}</div>`;
  }

  for (const r of data.results || []) {
    const cls = r.passed ? "pass" : "fail";
    const statusText = r.passed ? "PASS ✓" : "FAIL ✗";
    let bodyHtml = "";

    if (r.expected_preview || r.actual_preview) {
      bodyHtml += `<div class="muted">${escapeHtml(r.reason)}</div>`;
      if (!r.passed && r.inputs) {
        bodyHtml += Object.entries(r.inputs)
          .map(([k, v]) => renderDfTable(v, `输入 ${k}`))
          .join("");
      }
      if (r.expected_preview) {
        bodyHtml += renderDfTable(r.expected_preview, "预期输出 (Expected)");
      }
      if (r.actual_preview) {
        bodyHtml += renderDfTable(r.actual_preview, "你的输出 (Your Output)");
      } else if (r.actual_text) {
        bodyHtml += `<div class="kv-row"><span class="kv-label">Your Output</span><span class="kv-val">${escapeHtml(r.actual_text)}</span></div>`;
      }
    } else {
      bodyHtml += `
        ${r.input_text ? `<div class="kv-row"><span class="kv-label">Input</span><span class="kv-val">${escapeHtml(r.input_text)}</span></div>` : ""}
        <div class="kv-row"><span class="kv-label">Expected</span><span class="kv-val">${escapeHtml(r.expected_text)}</span></div>
        <div class="kv-row"><span class="kv-label">Output</span><span class="kv-val">${escapeHtml(r.actual_text)}</span></div>
        ${!r.passed && r.reason ? `<div class="kv-row"><span class="kv-label">Reason</span><span class="kv-val" style="color:var(--danger)">${escapeHtml(r.reason)}</span></div>` : ""}
      `;
    }

    if (r.traceback) {
      bodyHtml += `<div class="error-box">${escapeHtml(r.traceback)}</div>`;
    }
    if (r.stdout && r.stdout.trim()) {
      bodyHtml += `<div class="stdout-box">${escapeHtml(r.stdout)}</div>`;
    }

    html += `
      <div class="case-card ${cls}">
        <div class="case-head">
          <span>#${r.index} ${escapeHtml(r.name)}</span>
          <span>${statusText} · ${r.elapsed_ms} ms</span>
        </div>
        <div class="case-body">${bodyHtml}</div>
      </div>
    `;
  }

  out.innerHTML = html;
}

/* ==================== COOKBOOK & SANDBOX ==================== */
function renderCookbookList() {
  const list = $("#cookbook-list");
  list.innerHTML = state.cookbook
    .map(
      (cb) => `
      <div class="prob-item ${cb.id === state.activeCookbookId ? "active" : ""}" data-cb="${cb.id}">
        <div class="prob-item-left">
          <div class="prob-item-text">
            <span class="prob-item-title">${escapeHtml(cb.category)}</span>
            <span class="prob-item-zh">${escapeHtml(cb.summary)}</span>
          </div>
        </div>
      </div>
    `
    )
    .join("");

  list.querySelectorAll(".prob-item").forEach((el) => {
    el.addEventListener("click", () => selectCookbook(el.dataset.cb));
  });
}

function selectCookbook(cbId) {
  const cb = state.cookbook.find((x) => x.id === cbId);
  if (!cb) return;
  state.activeCookbookId = cb.id;
  $("#cb-title").textContent = cb.category;
  $("#cb-summary").textContent = cb.summary;
  $("#cb-code").textContent = cb.code;
  renderCookbookList();
}

function loadCookbookIntoSandbox(autoRun = true) {
  const cb = state.cookbook.find((x) => x.id === state.activeCookbookId);
  if (!cb) return;
  const ed = $("#sandbox-editor");
  ed.value = cb.code;
  updateGutter(ed, $("#sandbox-gutter"));
  if (autoRun) runSandbox();
}

async function runSandbox() {
  const btn = $("#sandbox-run-btn");
  const code = $("#sandbox-editor").value;
  btn.disabled = true;
  btn.textContent = "运行中...";
  $("#sandbox-summary").textContent = "执行中...";
  $("#sandbox-summary").className = "run-summary";

  try {
    const data = await apiFetch("/api/sandbox", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code }),
    });
    let html = "";
    if (!data.ok) {
      $("#sandbox-summary").textContent = `错误 (${data.elapsed_ms} ms)`;
      $("#sandbox-summary").className = "run-summary fail";
      html += `<div class="error-box">${escapeHtml(data.error)}</div>`;
    } else {
      $("#sandbox-summary").textContent = `执行成功 · ${data.elapsed_ms} ms`;
      $("#sandbox-summary").className = "run-summary pass";
    }
    if (data.sandbox_preview) {
      html += renderDfTable(data.sandbox_preview, "result DataFrame 预览");
    }
    if (data.stdout && data.stdout.trim()) {
      html += `<div class="stdout-box">${escapeHtml(data.stdout)}</div>`;
    }
    if (!html) {
      html = `<div class="empty-console">执行完成（无打印输出）。使用 print() 或将 DataFrame 赋值给 result 查看表格。</div>`;
    }
    $("#sandbox-output").innerHTML = html;
  } catch (err) {
    $("#sandbox-summary").textContent = "请求失败";
    $("#sandbox-summary").className = "run-summary fail";
    $("#sandbox-output").innerHTML = `<div class="error-box">${escapeHtml(err.message)}</div>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "▶ 运行沙盒 (Ctrl+Enter)";
  }
}

/* ==================== MODE, ROADMAP & TIMER ==================== */
function switchMode(mode) {
  state.mode = mode;
  $$(".mode-tab").forEach((t) => {
    const active = t.dataset.mode === mode;
    t.classList.toggle("active", active);
    t.setAttribute("aria-selected", active ? "true" : "false");
  });

  const bonusChip = $("#filter-bonus-chip");
  if (bonusChip) {
    const showBonus = mode === "studyplan";
    bonusChip.classList.toggle("hidden", !showBonus);
    if (!showBonus && state.filter === "bonus") {
      state.filter = "all";
      $$(".filter-chip").forEach((c) => c.classList.toggle("active", c.dataset.filter === "all"));
    }
  }

  if (mode === "cookbook") {
    $("#practice-workspace").classList.add("hidden");
    $("#cookbook-workspace").classList.remove("hidden");
    if (!state.activeCookbookId && state.cookbook.length) {
      selectCookbook(state.cookbook[0].id);
      loadCookbookIntoSandbox(false);
    }
  } else {
    $("#cookbook-workspace").classList.add("hidden");
    $("#practice-workspace").classList.remove("hidden");
    const targetList = state.problems.filter((p) => p.track === mode);
    const current = state.problems.find((p) => p.id === state.activeProblemId);
    if (!current || current.track !== mode) {
      if (targetList.length) selectProblem(targetList[0].id);
    } else {
      renderSidebar();
    }
  }
}

function renderRoadmapModal() {
  const meta = state.studyplanMeta || {};
  $("#roadmap-daily-goal").textContent = meta.daily_goal || "Everyday aim for 1-2 problems.";

  $("#prereq-list").innerHTML = (meta.prereqs || [])
    .map((item) => `<li>${escapeHtml(item)}</li>`)
    .join("");

  const links = [...(meta.prereq_resources || [])];
  if (meta.notion_url) {
    links.push({ title: "Notion Checklist 模板", url: meta.notion_url });
  }
  $("#prereq-links").innerHTML = links
    .map(
      (r) =>
        `<a class="resource-chip" href="${escapeHtml(r.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(r.title)} ↗</a>`
    )
    .join("");

  const solvedMap = state.progress.solved || {};
  $("#roadmap-weeks-grid").innerHTML = state.weeks
    .map((w) => {
      const probs = state.problems.filter((p) => p.track === "studyplan" && p.week === w.week);
      const done = probs.filter((p) => solvedMap[p.id]?.solved).length;
      const total = probs.length || 1;
      const pct = Math.round((done / total) * 100);
      const isDone = done === probs.length && probs.length > 0;
      const badge = w.is_bonus ? `<span class="sidebar-bonus-pill">Bonus</span>` : "";
      return `
        <div class="week-card ${isDone ? "done" : ""}" data-week="${w.week}">
          <div class="week-card-head">
            <span>${escapeHtml(w.title)}${badge}</span>
            <span class="group-progress ${isDone ? "done" : ""}">${done}/${probs.length}</span>
          </div>
          <div class="week-card-focus">${escapeHtml(w.focus)}</div>
          <div class="week-card-bar"><div class="week-card-bar-fill" style="width:${pct}%"></div></div>
        </div>
      `;
    })
    .join("");

  $$("#roadmap-weeks-grid .week-card").forEach((card) => {
    card.addEventListener("click", () => {
      const wk = Number(card.dataset.week);
      closeRoadmapModal();
      state.collapsedGroups.delete(`week-${wk}`);
      state.filter = "all";
      $$(".filter-chip").forEach((c) => c.classList.toggle("active", c.dataset.filter === "all"));
      if (state.mode !== "studyplan") {
        switchMode("studyplan");
      }
      const firstProb = state.problems.find((p) => p.track === "studyplan" && p.week === wk);
      if (firstProb) selectProblem(firstProb.id);
    });
  });
}

function openRoadmapModal() {
  renderRoadmapModal();
  $("#roadmap-modal").classList.remove("hidden");
}

function closeRoadmapModal() {
  $("#roadmap-modal").classList.add("hidden");
}

/* ==================== MANUAL SOLVED & BATCH RECORDS ==================== */
async function toggleSolved(problemId) {
  const p = state.problems.find((x) => x.id === problemId);
  if (!p) return;
  const currentlySolved = Boolean((state.progress.solved || {})[problemId]?.solved);
  const nextSolved = !currentlySolved;

  // Sync exact-title siblings across Study Plan & Sprint when marking solved
  const normTitle = p.title.trim().toLowerCase();
  const targetIds = state.problems
    .filter((x) => x.id === problemId || x.title.trim().toLowerCase() === normTitle)
    .map((x) => x.id);

  try {
    const res = await apiFetch("/api/solved/batch", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ problem_ids: targetIds, solved: nextSolved }),
    });
    state.progress = res.progress;
    updateProgressUI();
    renderSidebar();
    if (state.activeProblemId && targetIds.includes(state.activeProblemId)) {
      const statusEl = $("#prob-status");
      statusEl.textContent = nextSolved ? "已通过 ✓" : "待练习";
      statusEl.className = `status-pill status-toggle ${nextSolved ? "solved" : ""}`;
    }
  } catch (err) {
    $("#run-summary").textContent = err.message;
    $("#run-summary").className = "run-summary fail";
  }
}

function _normText(s) {
  return String(s || "")
    .toLowerCase()
    .replace(/\(.*?\)/g, " ")
    .replace(/[^a-z0-9\u4e00-\u9fff]+/g, " ")
    .trim();
}

function matchProblemsFromText(raw) {
  const tokens = raw
    .split(/[\n,;，；]+/)
    .map((t) => t.trim())
    .filter(Boolean);

  const matchedIds = new Set();
  const matchedProbs = [];
  const unmatched = [];

  for (const rawTok of tokens) {
    let foundAny = false;
    // 1. Check LeetCode URL slug
    const slugMatch = rawTok.match(/leetcode\.com\/problems\/([a-z0-9-]+)/i);
    const slug = slugMatch ? slugMatch[1].toLowerCase() : null;

    // 2. Check pure number or "#123"
    const numMatch = rawTok.match(/^#?(\d{1,5})$/);
    const num = numMatch ? numMatch[1] : null;

    const normTok = _normText(rawTok);

    for (const p of state.problems) {
      let hit = false;
      if (slug && p.leetcode_url && p.leetcode_url.toLowerCase().includes(`/problems/${slug}/`)) {
        hit = true;
      } else if (num) {
        const srcNums = (p.source || "").match(/#(\d+)/g) || [];
        if (srcNums.some((s) => s.slice(1) === num)) {
          hit = true;
        }
      } else if (normTok.length >= 2) {
        const nt = _normText(p.title);
        const nzh = _normText(p.title_zh);
        if (nt === normTok || nzh === normTok || (normTok.length >= 4 && (nt.includes(normTok) || nzh.includes(normTok)))) {
          hit = true;
        }
      }

      if (hit) {
        foundAny = true;
        if (!matchedIds.has(p.id)) {
          matchedIds.add(p.id);
          matchedProbs.push(p);
        }
      }
    }

    if (!foundAny) {
      unmatched.push(rawTok);
    }
  }
  return { matchedProbs, unmatched };
}

function renderRecordsStats() {
  const solvedCount = Object.values(state.progress.solved || {}).filter((v) => v?.solved).length;
  const draftCount = Object.keys(state.progress.drafts || {}).length;
  const noteCount = Object.values(state.progress.notes || {}).filter((v) => String(v || "").trim()).length;
  const bmCount = (state.progress.bookmarks || []).length;
  $("#records-stats").innerHTML = `
    <div class="stat-card"><span class="stat-card-val">${solvedCount} / ${state.problems.length}</span><span class="stat-card-lbl">已掌握题目</span></div>
    <div class="stat-card"><span class="stat-card-val">${bmCount}</span><span class="stat-card-lbl">已收藏题目</span></div>
    <div class="stat-card"><span class="stat-card-val">${noteCount}</span><span class="stat-card-lbl">个人复盘笔记</span></div>
    <div class="stat-card"><span class="stat-card-val">${draftCount}</span><span class="stat-card-lbl">代码草稿存档</span></div>
  `;
}

function updateBatchPreview() {
  const { matchedProbs, unmatched } = matchProblemsFromText($("#batch-input").value);
  const btn = $("#batch-apply-btn");
  btn.disabled = matchedProbs.length === 0;
  btn.textContent = `标记匹配题目为已掌握 (${matchedProbs.length})`;

  const chips = matchedProbs
    .map((p) => `<span class="match-chip">✓ ${escapeHtml(p.title)} <span class="muted">(${p.track})</span></span>`)
    .join("");
  const miss = unmatched
    .map((u) => `<span class="match-chip unmatched">? 未匹配: ${escapeHtml(u)}</span>`)
    .join("");
  $("#batch-preview").innerHTML = chips + miss;
}

function openRecordsModal() {
  renderRecordsStats();
  $("#batch-status-msg").textContent = "";
  $("#backup-status-msg").textContent = "";
  updateBatchPreview();
  $("#records-modal").classList.remove("hidden");
}

function closeRecordsModal() {
  $("#records-modal").classList.add("hidden");
}

function updateTimerDisplay() {
  const m = String(Math.floor(state.timerSeconds / 60)).padStart(2, "0");
  const s = String(state.timerSeconds % 60).padStart(2, "0");
  $("#timer-display").textContent = `${m}:${s}`;
}

function toggleTimer() {
  const box = $(".timer-box");
  const btn = $("#timer-toggle");
  if (state.timerRunning) {
    clearInterval(state.timerInterval);
    state.timerRunning = false;
    box.classList.remove("running");
    btn.textContent = "继续";
  } else {
    state.timerRunning = true;
    box.classList.add("running");
    btn.textContent = "暂停";
    state.timerInterval = setInterval(() => {
      if (state.timerSeconds > 0) {
        state.timerSeconds -= 1;
        updateTimerDisplay();
      } else {
        clearInterval(state.timerInterval);
        state.timerRunning = false;
        box.classList.remove("running");
        btn.textContent = "时间到!";
      }
    }, 1000);
  }
}

/* ==================== INIT ==================== */
async function init() {
  let data;
  try {
    data = await apiFetch("/api/curriculum");
  } catch (err) {
    $("#prob-title").textContent = "无法加载题库";
    $("#prob-desc").innerHTML = `<div class="error-box">${escapeHtml(err.message)}</div>`;
    return;
  }
  state.studyplanMeta = data.studyplan_meta || null;
  state.weeks = data.weeks || [];
  state.days = data.days || [];
  state.dfCategories = data.df_categories || [];
  state.problems = data.problems || [];
  state.cookbook = data.cookbook || [];
  state.progress = data.progress || { solved: {}, drafts: {}, bookmarks: [], notes: {} };

  updateProgressUI();

  // Mode nav
  $$(".mode-tab").forEach((btn) => {
    btn.addEventListener("click", () => switchMode(btn.dataset.mode));
  });

  // Subtabs
  $$(".subtab").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.subtab;
      $$(".subtab").forEach((b) => b.classList.toggle("active", b === btn));
      $$(".subpanel").forEach((p) => p.classList.toggle("active", p.id === `panel-${target}`));
    });
  });

  // Filters & search
  $$(".filter-chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      state.filter = chip.dataset.filter;
      $$(".filter-chip").forEach((c) => c.classList.toggle("active", c === chip));
      renderSidebar();
    });
  });
  $("#search-input").addEventListener("input", (e) => {
    state.search = e.target.value;
    renderSidebar();
  });

  // Code editors
  attachCodeEditorBehavior(
    $("#code-editor"),
    $("#editor-gutter"),
    runCurrentProblem,
    () => {
      $("#draft-status").textContent = "编辑中...";
      clearTimeout(state.draftTimer);
      state.draftTimer = setTimeout(async () => {
        if (!state.activeProblemId) return;
        const code = $("#code-editor").value;
        try {
          await apiFetch("/api/draft", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ problem_id: state.activeProblemId, code }),
          });
          state.progress.drafts[state.activeProblemId] = code;
          $("#draft-status").textContent = "草稿已自动保存";
        } catch {
          $("#draft-status").textContent = "草稿未同步";
        }
      }, 600);
    }
  );

  attachCodeEditorBehavior($("#sandbox-editor"), $("#sandbox-gutter"), runSandbox, null);

  // Actions
  $("#run-btn").addEventListener("click", runCurrentProblem);
  $("#prob-status").addEventListener("click", () => {
    if (state.activeProblemId) toggleSolved(state.activeProblemId);
  });
  $("#reset-code-btn").addEventListener("click", () => {
    const p = state.problems.find((x) => x.id === state.activeProblemId);
    if (!p) return;
    $("#code-editor").value = p.starter_code || "";
    updateGutter($("#code-editor"), $("#editor-gutter"));
    $("#draft-status").textContent = "已重置为模板";
  });

  $("#copy-solution-btn").addEventListener("click", () => {
    const p = state.problems.find((x) => x.id === state.activeProblemId);
    if (!p) return;
    $("#code-editor").value = p.solution_code || "";
    updateGutter($("#code-editor"), $("#editor-gutter"));
    $("#draft-status").textContent = "已载入参考解";
  });

  $("#bookmark-btn").addEventListener("click", async () => {
    if (!state.activeProblemId) return;
    try {
      const res = await apiFetch("/api/bookmark", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problem_id: state.activeProblemId }),
      });
      state.progress = res.progress;
      const bm = (state.progress.bookmarks || []).includes(state.activeProblemId);
      $("#bookmark-btn").textContent = bm ? "★" : "☆";
      $("#bookmark-btn").classList.toggle("bookmarked", bm);
      renderSidebar();
    } catch (err) {
      $("#run-summary").textContent = err.message;
      $("#run-summary").className = "run-summary fail";
    }
  });

  $("#save-note-btn").addEventListener("click", async () => {
    if (!state.activeProblemId) return;
    const note = $("#note-textarea").value;
    try {
      const res = await apiFetch("/api/note", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problem_id: state.activeProblemId, note }),
      });
      state.progress = res.progress;
      $("#note-saved-msg").textContent = "笔记已保存 ✓";
    } catch (err) {
      $("#note-saved-msg").textContent = `保存失败: ${err.message}`;
    }
  });

  // Cookbook buttons
  $("#cb-load-btn").addEventListener("click", () => loadCookbookIntoSandbox(true));
  $("#cb-copy-btn").addEventListener("click", () => {
    navigator.clipboard?.writeText($("#cb-code").textContent || "");
    $("#cb-copy-btn").textContent = "已复制 ✓";
    setTimeout(() => ($("#cb-copy-btn").textContent = "复制代码"), 1200);
  });
  $("#sandbox-run-btn").addEventListener("click", runSandbox);

  // Roadmap & Records Modals
  $("#roadmap-btn").addEventListener("click", openRoadmapModal);
  $("#roadmap-close-btn").addEventListener("click", closeRoadmapModal);
  $("#roadmap-modal").addEventListener("click", (e) => {
    if (e.target === $("#roadmap-modal")) closeRoadmapModal();
  });

  $("#records-btn").addEventListener("click", openRecordsModal);
  $("#records-close-btn").addEventListener("click", closeRecordsModal);
  $("#records-modal").addEventListener("click", (e) => {
    if (e.target === $("#records-modal")) closeRecordsModal();
  });
  $("#batch-input").addEventListener("input", updateBatchPreview);
  $("#batch-apply-btn").addEventListener("click", async () => {
    const { matchedProbs } = matchProblemsFromText($("#batch-input").value);
    if (!matchedProbs.length) return;
    const ids = matchedProbs.map((p) => p.id);
    try {
      const res = await apiFetch("/api/solved/batch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problem_ids: ids, solved: true }),
      });
      state.progress = res.progress;
      updateProgressUI();
      renderSidebar();
      renderRecordsStats();
      if (state.activeProblemId && ids.includes(state.activeProblemId)) {
        const statusEl = $("#prob-status");
        statusEl.textContent = "已通过 ✓";
        statusEl.className = "status-pill status-toggle solved";
      }
      $("#batch-status-msg").textContent = `已保存 ${res.updated} 道做题记录 ✓`;
    } catch (err) {
      $("#batch-status-msg").textContent = `保存失败: ${err.message}`;
    }
  });

  $("#export-progress-btn").addEventListener("click", async () => {
    try {
      const prog = await apiFetch("/api/progress/export");
      const blob = new Blob([JSON.stringify(prog, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `pysprint-progress-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
      $("#backup-status-msg").textContent = "已导出备份文件 ✓";
    } catch (err) {
      $("#backup-status-msg").textContent = `导出失败: ${err.message}`;
    }
  });

  $("#import-progress-file").addEventListener("change", async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const parsed = JSON.parse(text);
      const res = await apiFetch("/api/progress/import", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ data: parsed, merge: true }),
      });
      state.progress = res.progress;
      updateProgressUI();
      renderSidebar();
      renderRecordsStats();
      if (state.activeProblemId) selectProblem(state.activeProblemId);
      $("#backup-status-msg").textContent = "已合并导入备份记录 ✓";
    } catch (err) {
      $("#backup-status-msg").textContent = `导入失败: ${err.message}`;
    } finally {
      e.target.value = "";
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      if (!$("#roadmap-modal").classList.contains("hidden")) closeRoadmapModal();
      if (!$("#records-modal").classList.contains("hidden")) closeRecordsModal();
    }
  });

  // Timer & Theme & Mobile sidebar
  $("#timer-toggle").addEventListener("click", toggleTimer);
  $("#timer-reset").addEventListener("click", () => {
    clearInterval(state.timerInterval);
    state.timerRunning = false;
    state.timerSeconds = 25 * 60;
    $(".timer-box").classList.remove("running");
    $("#timer-toggle").textContent = "开始计时";
    updateTimerDisplay();
  });

  $("#theme-toggle").addEventListener("click", () => {
    const isLight = document.body.classList.toggle("theme-light");
    document.body.classList.toggle("theme-dark", !isLight);
    $("#theme-toggle").textContent = isLight ? "☾" : "☀";
  });

  $("#sidebar-toggle").addEventListener("click", () => {
    $("#sidebar").classList.toggle("open");
  });

  // Load initial problem in active mode ('studyplan')
  const initialList = state.problems.filter((p) => p.track === state.mode);
  if (initialList.length) {
    selectProblem(initialList[0].id);
  } else if (state.problems.length) {
    selectProblem(state.problems[0].id);
  }
}

init();
