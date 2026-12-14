/* ==========================================================================
   Curso IA Partner · motor de estudio
   Navegación, progreso, quizzes, tareas y navegación entre módulos.
   ========================================================================== */
(function () {
  "use strict";

  const MODULOS = [
    { n: 1, slug: "01-modelo",         titulo: "El negocio del IA Partner",    resumen: "Qué vende, qué no vende y cómo se cobra.", nivel: "Base",     tiempo: "40 min" },
    { n: 2, slug: "02-mapa",           titulo: "MAPA y diagnóstico",           resumen: "Mapear, aislar, poner precio y atacar una fuga.", nivel: "Base",     tiempo: "35 min" },
    { n: 3, slug: "03-nicho-oferta",   titulo: "Nicho, actores y oferta",      resumen: "A quién le vendés, a quién le hablás y qué ofrecés.", nivel: "Práctica", tiempo: "40 min" },
    { n: 4, slug: "04-precios",        titulo: "Precios, ROI y rentabilidad",  resumen: "Piso, techo, valor recuperado y retainer.", nivel: "Práctica", tiempo: "35 min" },
    { n: 5, slug: "05-entrega",        titulo: "Entrega y operación",          resumen: "Piloto, métricas, SOP y relación con el cliente.", nivel: "Práctica", tiempo: "35 min" },
    { n: 6, slug: "06-claude-code",    titulo: "Claude Code y stack técnico",  resumen: "Contexto, CLAUDE.md, skills, MCP, multiagentes y RAG local.", nivel: "Técnico", tiempo: "45 min" },
    { n: 7, slug: "07-plan",           titulo: "Captación y plan de 90 días",  resumen: "Primer cliente, contenido, prospección y roadmap.", nivel: "Aplicación", tiempo: "40 min" }
  ];

  const TOTAL = MODULOS.length;
  const STORAGE_KEY = "ia-partner-v1";
  const $  = (sel, ctx) => (ctx || document).querySelector(sel);
  const $$ = (sel, ctx) => Array.from((ctx || document).querySelectorAll(sel));
  const body = document.body;
  const ROOT = (body.dataset.root || "").replace(/\/$/, "");
  const PAGE = body.dataset.page || "inicio";
  const CURRENT = parseInt(body.dataset.module || "0", 10);
  const url = (path) => (ROOT ? ROOT + "/" : "./") + path;

  const defaultState = { v: 1, nombre: "", inicio: null, modulos: {}, tareas: {}, quiz: {} };
  let state = loadState();

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return { ...defaultState };
      const p = JSON.parse(raw);
      return { ...defaultState, ...p, modulos: p.modulos || {}, tareas: p.tareas || {}, quiz: p.quiz || {} };
    } catch (e) { return { ...defaultState }; }
  }
  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
  }
  function isDone(n) { return !!(state.modulos[n] && state.modulos[n].done); }
  function doneCount() { return MODULOS.filter((m) => isDone(m.n)).length; }
  function setDone(n, value) {
    state.modulos[n] = state.modulos[n] || {};
    state.modulos[n].done = value;
    state.modulos[n].doneAt = value ? new Date().toISOString() : null;
    if (!state.inicio) state.inicio = new Date().toISOString();
    saveState();
  }

  const LOGO = `
    <svg class="brand__mark" viewBox="0 0 44 44" role="img" aria-label="Curso IA Partner">
      <rect x="1" y="1" width="42" height="42" rx="12" fill="#1f4436"/>
      <path d="M11 31V13h7v18h-7zm11 0V13h6l7 18h-6l-2-6h-5l2 6h-2z" fill="#d8a24a"/>
    </svg>`;

  function renderHeader() {
    const el = $("#topbar");
    if (!el) return;
    const links = [
      { href: url("index.html"), label: "Inicio", page: "inicio" },
      { href: url("index.html#ruta"), label: "La ruta", page: "ruta" },
      { href: url("proyecto.html"), label: "Proyecto", page: "proyecto" },
      { href: url("recursos.html"), label: "Recursos", page: "recursos" }
    ];
    el.className = "topbar";
    el.innerHTML = `
      <a class="brand" href="${url("index.html")}">
        ${LOGO}
        <span class="brand__text"><span class="brand__name">IA Partner</span><span class="brand__tag">Curso de estudio</span></span>
      </a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="topnav" aria-label="Abrir menú de navegación">☰</button>
      <nav class="topnav" id="topnav" aria-label="Navegación principal">
        ${links.map((l) => `<a href="${l.href}" class="${PAGE === l.page ? "is-active" : ""}">${l.label}</a>`).join("")}
      </nav>
      <div class="topbar__progress" title="Tu avance">
        <div class="ring" style="--p:${(doneCount() / TOTAL) * 100}"><span>${doneCount()}/${TOTAL}</span></div>
        <span class="progress-label"><b>Tu avance</b>${doneCount() === TOTAL ? "Curso completo" : "módulos estudiados"}</span>
      </div>`;
  }

  function initMenu() {
    const btn = $(".menu-btn"); const nav = $("#topnav");
    if (!btn || !nav) return;
    btn.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "✕" : "☰";
    });
    nav.addEventListener("click", (e) => {
      if (e.target.closest("a")) {
        nav.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); btn.textContent = "☰";
      }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); btn.textContent = "☰"; btn.focus();
      }
    });
  }

  function renderSidebar() {
    const el = $("#sidebar"); if (!el) return;
    const items = MODULOS.map((m) => {
      const active = m.n === CURRENT;
      const done = isDone(m.n);
      return `<li><a class="side-link ${active ? "is-active" : ""}" href="${url("modulos/" + m.slug + ".html")}" ${active ? 'aria-current="page"' : ""}>
        <span class="side-link__num">${String(m.n).padStart(2, "0")}</span>
        <span>${m.titulo}</span>
        <span class="side-link__state">${done ? "✓" : ""}</span>
      </a></li>`;
    }).join("");
    el.className = "sidebar";
    el.innerHTML = `
      <p class="sidebar__title">Ruta de estudio</p>
      <ul class="side-list">${items}</ul>
      <div class="sidebar__extra">
        <a class="side-link" href="${url("proyecto.html")}"><span class="side-link__num">★</span><span>Proyecto final</span><span></span></a>
        <a class="side-link" href="${url("recursos.html")}"><span class="side-link__num">▤</span><span>Recursos y fuente</span><span></span></a>
      </div>
      <p class="sidebar__note"><b>Curso de estudio</b>7 módulos, uno o dos por sesión. El progreso queda en este navegador.</p>`;
    const layout = $(".layout");
    if (layout && !$(".mobile-nav")) {
      const det = document.createElement("details");
      det.className = "mobile-nav";
      const current = MODULOS.find((m) => m.n === CURRENT);
      det.innerHTML = `<summary>${current ? `Módulo ${String(current.n).padStart(2, "0")} · ${current.titulo}` : "Ir a un módulo"}</summary><ul class="side-list">${items}</ul>`;
      layout.insertBefore(det, layout.firstChild);
    }
  }

  function renderFooter() {
    const el = $("#footer"); if (!el) return;
    el.className = "footer";
    el.innerHTML = `
      <div class="footer__inner">
        <div class="footer__brand">
          <a class="brand" href="${url("index.html")}" style="margin-bottom:12px">
            ${LOGO}<span class="brand__text"><span class="brand__name">IA Partner</span><span class="brand__tag">Curso de estudio</span></span>
          </a>
          <p>Un curso para entender el negocio de ser socio de IA: diagnóstico, oferta, precios, entrega y stack técnico.</p>
        </div>
        <div>
          <h4>Curso</h4>
          <ul>
            <li><a href="${url("index.html#ruta")}">La ruta</a></li>
            <li><a href="${url("proyecto.html")}">Proyecto final</a></li>
            <li><a href="${url("recursos.html")}">Recursos</a></li>
          </ul>
        </div>
        <div>
          <h4>Fuente</h4>
          <ul>
            <li><a href="https://www.youtube.com/watch?v=BMbg9SvJuc8" target="_blank" rel="noopener">Curso Definitivo de IA Partner</a></li>
            <li><span class="small">Agustín Medina · 8 h</span></li>
            <li><span class="small">Adaptación y textos propios</span></li>
          </ul>
        </div>
      </div>
      <div class="footer__bottom">
        <span>© ${new Date().getFullYear()} IA Partner · Curso de estudio para Leonardo Esperon.</span>
        <span>Progreso local, sin cuentas ni servidor. <button type="button" data-reset-progress>Reiniciar avance</button></span>
      </div>`;
  }

  function updateProgressUI() {
    $$(".ring").forEach((r) => {
      r.style.setProperty("--p", (doneCount() / TOTAL) * 100);
      const s = $("span", r); if (s) s.textContent = `${doneCount()}/${TOTAL}`;
    });
    $$(".ruta-item").forEach((item) => {
      const n = parseInt(item.dataset.module || "0", 10); if (!n) return;
      item.classList.toggle("is-done", isDone(n));
      const num = $(".ruta-item__num", item); if (num && isDone(n)) num.textContent = "✓";
    });
    $$(".side-link").forEach((link) => {
      const href = link.getAttribute("href") || "";
      const m = MODULOS.find((x) => href.indexOf(x.slug) !== -1);
      if (m) { const st = $(".side-link__state", link); if (st) st.textContent = isDone(m.n) ? "✓" : ""; }
    });
  }

  function initQuizzes() {
    $$(".quiz").forEach((quiz) => {
      const key = quiz.dataset.quiz || "m" + CURRENT;
      const qs = $$(".quiz-q", quiz);
      const saved = (state.quiz[key] && state.quiz[key].answers) || {};
      const total = qs.length;
      const progressEl = $(".quiz-progress", quiz);
      function correctCount() { return qs.filter((q) => q.classList.contains("is-correct")).length; }
      function refresh() {
        if (progressEl) progressEl.innerHTML = `<b>${correctCount()}</b> de ${total} correctas${correctCount() === total ? " · ¡completo!" : ""}`;
        if (correctCount() === total) {
          const btn = $(".js-complete"); if (btn) btn.disabled = false;
          const status = $("[data-complete-status]");
          if (status && !isDone(CURRENT)) status.textContent = "Quiz aprobado. Ya puedes cerrar el módulo.";
        }
      }
      qs.forEach((q, qi) => {
        const opts = $$(".quiz-opt", q);
        const fb = $(".quiz-feedback", q);
        const explain = q.dataset.explain || "";
        const correct = q.dataset.correct;
        function mark(opt) {
          q.classList.add("is-correct"); opt.classList.add("is-correct");
          opts.forEach((o) => { o.disabled = true; });
          if (fb) { fb.className = "quiz-feedback is-visible is-ok"; fb.innerHTML = `<strong>Correcto.</strong> ${explain}`; }
        }
        if (saved[qi] && saved[qi] === correct) {
          const opt = opts.find((o) => o.dataset.opt === correct); if (opt) mark(opt);
        }
        opts.forEach((opt) => {
          opt.addEventListener("click", () => {
            if (q.classList.contains("is-correct")) return;
            opts.forEach((o) => o.classList.remove("is-wrong"));
            if (opt.dataset.opt === correct) {
              mark(opt);
              state.quiz[key] = state.quiz[key] || { answers: {} };
              state.quiz[key].answers[qi] = correct;
              saveState(); refresh();
            } else {
              opt.classList.add("is-wrong"); opt.disabled = true;
              if (fb) { fb.className = "quiz-feedback is-visible is-no"; fb.innerHTML = "<strong>Todavía no.</strong> Vuelve a leer la opción y prueba de nuevo."; }
            }
          });
        });
      });
      const reset = $(".quiz-reset", quiz);
      if (reset) reset.addEventListener("click", () => {
        qs.forEach((q) => {
          q.classList.remove("is-correct");
          $$(".quiz-opt", q).forEach((o) => { o.disabled = false; o.classList.remove("is-correct", "is-wrong"); });
          const fb = $(".quiz-feedback", q); if (fb) { fb.className = "quiz-feedback"; fb.textContent = ""; }
        });
        state.quiz[key] = { answers: {} }; saveState(); refresh();
        const btn = $(".js-complete"); if (btn && !isDone(CURRENT)) btn.disabled = true;
      });
      refresh();
    });
  }

  function initTasks() {
    $$('input[type="checkbox"][data-task]').forEach((cb) => {
      const id = cb.dataset.task;
      cb.checked = !!state.tareas[id];
      cb.addEventListener("change", () => {
        state.tareas[id] = cb.checked; saveState();
        const box = cb.closest(".task-box");
        if (box) {
          const cbs = $$('input[type="checkbox"][data-task]', box);
          const done = cbs.filter((c) => c.checked).length;
          const el = $(".task-progress", box);
          if (el) el.innerHTML = `${done} de ${cbs.length} pasos marcados${done === cbs.length ? " · tarea completa ✓" : ""}`;
        }
      });
    });
  }

  function initComplete() {
    const btn = $(".js-complete"); if (!btn || !CURRENT) return;
    const status = $("[data-complete-status]");
    function paint() {
      const done = isDone(CURRENT);
      btn.textContent = done ? "Módulo completado ✓ (clic para desmarcar)" : "Marcar módulo como completado";
      btn.classList.toggle("is-done", done);
      if (status) {
        status.textContent = done ? "Listo: este módulo cuenta para tu avance." : "Completa el quiz para habilitar este botón.";
        status.classList.toggle("is-done", done);
      }
    }
    const quiz = $(".quiz");
    const all = quiz ? $$(".quiz-q", quiz).every((q) => q.classList.contains("is-correct")) : true;
    if (all || isDone(CURRENT)) btn.disabled = false;
    paint();
    btn.addEventListener("click", () => {
      if (!isDone(CURRENT) && btn.disabled) return;
      setDone(CURRENT, !isDone(CURRENT)); paint(); updateProgressUI();
    });
  }

  function initModNav() {
    const el = $("#modnav"); if (!el || !CURRENT) return;
    const prev = MODULOS.find((m) => m.n === CURRENT - 1);
    const next = MODULOS.find((m) => m.n === CURRENT + 1);
    let html = "";
    if (prev) html += `<a href="${url("modulos/" + prev.slug + ".html")}"><span class="dir">← Módulo ${String(prev.n).padStart(2, "0")}</span><b>${prev.titulo}</b></a>`;
    else html += `<a href="${url("index.html#ruta")}"><span class="dir">← Volver</span><b>La ruta</b></a>`;
    if (next) html += `<a href="${url("modulos/" + next.slug + ".html")}"><span class="dir">Módulo ${String(next.n).padStart(2, "0")} →</span><b>${next.titulo}</b></a>`;
    else html += `<a href="${url("proyecto.html")}"><span class="dir">Siguiente →</span><b>Proyecto final</b></a>`;
    el.innerHTML = html;
  }

  function initCopy() {
    $$(".copy").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const sel = btn.dataset.copy;
        const target = sel ? $(sel) : btn.closest(".code, .prompt, .snippet") && $("code", btn.closest(".code, .prompt, .snippet"));
        if (!target) return;
        const text = target.innerText;
        try { await navigator.clipboard.writeText(text); } catch (e) {
          const ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
          document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); } catch (err) {} ta.remove();
        }
        const original = btn.textContent; btn.textContent = "Copiado ✓"; btn.classList.add("is-done");
        setTimeout(() => { btn.textContent = original; btn.classList.remove("is-done"); }, 1600);
      });
    });
  }

  function initReadbar() {
    if (!CURRENT) return;
    const bar = document.createElement("div"); bar.className = "readbar"; bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    const update = () => {
      const h = document.documentElement; const max = h.scrollHeight - h.clientHeight;
      bar.style.width = max > 0 ? (h.scrollTop / max) * 100 + "%" : "0%";
    };
    document.addEventListener("scroll", update, { passive: true }); update();
  }

  renderHeader(); initMenu(); renderSidebar(); renderFooter();
  initQuizzes(); initTasks(); initComplete(); initModNav(); initCopy(); initReadbar();
  updateProgressUI();
  $$("[data-reset-progress]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!window.confirm("¿Borrar el avance guardado en este navegador?")) return;
      try { localStorage.removeItem(STORAGE_KEY); } catch (e) {}
      state = { ...defaultState }; saveState(); window.location.reload();
    });
  });
})();
