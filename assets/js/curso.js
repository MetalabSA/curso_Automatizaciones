/* ==========================================================================
   Curso "Automatiza tu negocio: de 0 a 100 con IA"
   Motor del sitio: navegación, progreso, quizzes, tareas y certificado.
   Sin dependencias. Funciona en GitHub Pages y en local.
   ========================================================================== */
(function () {
  "use strict";

  /* ---------------------------------------------------------------------- *
   * 1. Configuración del curso
   * ---------------------------------------------------------------------- */
  const MODULOS = [
    { n: 1,  slug: "01-fundamentos",        titulo: "Automatizar sin humo",            resumen: "El mapa de 0 a 100: qué automatizar, qué no y cuánto vale.", nivel: "Cero",      semana: 1 },
    { n: 2,  slug: "02-n8n",                titulo: "n8n sin miedo",                   resumen: "El tablero, las fichas y tu primer flujo real.", nivel: "Cero",     semana: 2 },
    { n: 3,  slug: "03-ia-practica",        titulo: "IA que trabaja",                  resumen: "Prompts, tokens y salidas confiables para tareas reales.", nivel: "Inicial",     semana: 3 },
    { n: 4,  slug: "04-google-workspace",   titulo: "Tu negocio conectado",            resumen: "Google Workspace como sistema operativo de tu PyME.", nivel: "Inicial",        semana: 4 },
    { n: 5,  slug: "05-rag",                titulo: "Tu conocimiento disponible",      resumen: "RAG y asistentes que responden con tus propios documentos.", nivel: "Intermedio", semana: 5 },
    { n: 6,  slug: "06-agentes",            titulo: "Agentes: la IA que decide y actúa", resumen: "Herramientas, memoria y límites de un agente bien diseñado.", nivel: "Intermedio", semana: 6 },
    { n: 7,  slug: "07-agentes-produccion", titulo: "Agentes en el mundo real",        resumen: "Canales, memoria, aprobaciones y derivación a humanos.", nivel: "Avanzado",   semana: 7 },
    { n: 8,  slug: "08-orquestacion",       titulo: "Orquesta",                        resumen: "Subflujos, MCP y equipos de agentes que colaboran.", nivel: "Avanzado",        semana: 8 },
    { n: 9,  slug: "09-produccion",         titulo: "Producción sin sustos",           resumen: "Seguridad, costos, métricas y plan de incidentes.", nivel: "Avanzado",            semana: 9 },
    { n: 10, slug: "10-escalar",            titulo: "Escalar",                         resumen: "De automatización suelta a ventaja competitiva del negocio.", nivel: "De 100", semana: 10 }
  ];

  const TOTAL = MODULOS.length;
  const STORAGE_KEY = "curso-automatiza-v1";

  /* ---------------------------------------------------------------------- *
   * MODO COHORTE (desbloqueo semanal)
   * ----------------------------------------------------------------------
   * Para dictar el curso en vivo, pon activo: true y la fecha de la clase 1
   * en `inicio` (ISO con offset, por ejemplo "2027-03-02T19:00:00-03:00").
   * Cada módulo se habilita 7 días después del anterior, a la misma hora.
   *
   * `inicio` es la fecha de la Semana 0. El módulo 1 se abre 7 días después;
   * el 2 a los 14; y así. Si no usás Semana 0, poné incluirSemanaCero: false.
   * Para revisar un módulo antes de la clase, agrega ?preview=1 a la URL.
   *
   * Importante: es un desbloqueo pedagógico, no seguridad. El HTML de todos
   * los módulos sigue en el repositorio. Si necesitas bloqueo real, publica
   * cada módulo recién en su semana.
   * ---------------------------------------------------------------------- */
  const COHORTE = {
    activo: false,
    inicio: "2027-03-02T19:00:00-03:00",
    intervaloDias: 7,
    incluirSemanaCero: true
  };
  const PREVIEW = new URLSearchParams(window.location.search).has("preview");
  let BLOQUEADO = false;

  const $  = (sel, ctx) => (ctx || document).querySelector(sel);
  const $$ = (sel, ctx) => Array.from((ctx || document).querySelectorAll(sel));

  const body = document.body;
  const ROOT = (body.dataset.root || "").replace(/\/$/, "");
  const PAGE = body.dataset.page || "inicio";
  const CURRENT = parseInt(body.dataset.module || "0", 10);
  const url = (path) => (ROOT ? ROOT + "/" : "./") + path;

  function cohorteActiva() {
    return !!COHORTE.activo && !PREVIEW;
  }

  function fechaDesbloqueo(n) {
    const base = new Date(COHORTE.inicio);
    if (isNaN(base.getTime())) return null;
    const dias = Number(COHORTE.intervaloDias) || 7;
    const semanasPrevias = COHORTE.incluirSemanaCero === false ? n - 1 : n;
    return new Date(base.getTime() + semanasPrevias * dias * 86400000);
  }

  function moduloAbierto(n) {
    if (!cohorteActiva()) return true;
    const fecha = fechaDesbloqueo(n);
    return !fecha || Date.now() >= fecha.getTime();
  }

  function fechaLarga(fecha) {
    if (!fecha) return "";
    return new Intl.DateTimeFormat("es-AR", {
      weekday: "long", day: "numeric", month: "long", hour: "2-digit", minute: "2-digit", hour12: false
    }).format(fecha).replace(",", "");
  }

  function fechaCorta(fecha) {
    if (!fecha) return "";
    return new Intl.DateTimeFormat("es-AR", { day: "2-digit", month: "short" }).format(fecha);
  }

  /* ---------------------------------------------------------------------- *
   * 2. Estado y persistencia
   * ---------------------------------------------------------------------- */
  const defaultState = { v: 1, nombre: "", inicio: null, modulos: {}, tareas: {}, quiz: {} };

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return { ...defaultState };
      const parsed = JSON.parse(raw);
      return {
        ...defaultState,
        ...parsed,
        modulos: parsed.modulos || {},
        tareas: parsed.tareas || {},
        quiz: parsed.quiz || {}
      };
    } catch (e) {
      return { ...defaultState };
    }
  }

  let state = loadState();

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (e) {
      /* modo privado o file:// sin storage: seguimos en memoria */
    }
    document.dispatchEvent(new CustomEvent("curso:update"));
  }

  function doneCount() {
    return MODULOS.filter((m) => state.modulos[m.n] && state.modulos[m.n].done).length;
  }

  function isDone(n) {
    return !!(state.modulos[n] && state.modulos[n].done);
  }

  function setDone(n, value) {
    state.modulos[n] = state.modulos[n] || {};
    state.modulos[n].done = value;
    state.modulos[n].doneAt = value ? new Date().toISOString() : null;
    if (!state.inicio) state.inicio = new Date().toISOString();
    saveState();
  }

  /* ---------------------------------------------------------------------- *
   * 3. Header, sidebar, footer
   * ---------------------------------------------------------------------- */
  const LOGO = `
    <svg class="brand__mark" viewBox="0 0 44 44" role="img" aria-label="Automatiza 0 a 100">
      <rect x="1" y="1" width="42" height="42" rx="12" fill="#241a12"/>
      <path d="M13 15h8a5 5 0 0 1 0 10h-4a5 5 0 0 0 0 10h8" fill="none" stroke="#d8a24a" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="13" cy="15" r="3.2" fill="#fbf7f0"/>
      <circle cx="31" cy="35" r="3.2" fill="#b6522e"/>
    </svg>`;

  function renderHeader() {
    const el = $("#topbar");
    if (!el) return;
    const links = [
      { href: url("index.html"), label: "Inicio", page: "inicio" },
      { href: url("index.html#ruta"), label: "Los 10 módulos", page: "ruta" },
      { href: url("proyecto.html"), label: "Proyecto final", page: "proyecto" },
      { href: url("recursos.html"), label: "Recursos", page: "recursos" },
      { href: url("instructor.html"), label: "Instructor", page: "instructor" },
      { href: url("certificado.html"), label: "Certificado", page: "certificado" }
    ];
    el.className = "topbar";
    el.innerHTML = `
      <a class="brand" href="${url("index.html")}">
        ${LOGO}
        <span class="brand__text">
          <span class="brand__name">Automatiza</span>
          <span class="brand__tag">de 0 a 100 con IA</span>
        </span>
      </a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="topnav" aria-label="Abrir menú de navegación">☰</button>
      <nav class="topnav" id="topnav" aria-label="Navegación principal">
        ${links.map((l) => `<a href="${l.href}" class="${PAGE === l.page ? "is-active" : ""}">${l.label}</a>`).join("")}
      </nav>
      <div class="topbar__progress" title="Tu progreso en el curso">
        <div class="ring" style="--p:${(doneCount() / TOTAL) * 100}"><span>${doneCount()}/${TOTAL}</span></div>
        <span class="progress-label"><b>Tu progreso</b>${doneCount() === TOTAL ? "Curso completo" : "módulos cerrados"}</span>
      </div>`;
  }

  function initMenu() {
    const btn = $(".menu-btn");
    const nav = $("#topnav");
    if (!btn || !nav) return;
    btn.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "✕" : "☰";
    });
    nav.addEventListener("click", (e) => {
      if (e.target.closest("a")) {
        nav.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
        btn.textContent = "☰";
      }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
        btn.textContent = "☰";
        btn.focus();
      }
    });
  }

  function renderSidebar() {
    const el = $("#sidebar");
    if (!el) return;
    const items = MODULOS.map((m) => {
      const done = isDone(m.n);
      const active = m.n === CURRENT;
      const abierto = moduloAbierto(m.n);
      const estado = !abierto ? "🔒" : (done ? "✓" : "");
      const titulo = !abierto ? ` title="Se habilita el ${fechaLarga(fechaDesbloqueo(m.n))}"` : "";
      return `<li><a class="side-link ${active ? "is-active" : ""} ${!abierto ? "is-locked" : ""}" href="${url("modulos/" + m.slug + ".html")}" ${active ? 'aria-current="page"' : ""}${titulo}>
        <span class="side-link__num">${String(m.n).padStart(2, "0")}</span>
        <span>${m.titulo}</span>
        <span class="side-link__state">${estado}</span>
      </a></li>`;
    }).join("");

    el.className = "sidebar";
    el.innerHTML = `
      <p class="sidebar__title">Ruta del curso</p>
      <ul class="side-list">${items}</ul>
      <div class="sidebar__extra">
        <a class="side-link" href="${url("empezar.html")}"><span class="side-link__num">00</span><span>Puesta a punto</span><span></span></a>
        <a class="side-link" href="${url("quick-wins.html")}"><span class="side-link__num">0</span><span>Semana 0 · ChatGPT</span><span></span></a>
        <a class="side-link" href="${url("google.html")}"><span class="side-link__num">G</span><span>Conectar Google</span><span></span></a>
        <a class="side-link" href="${url("telegram.html")}"><span class="side-link__num">✈</span><span>Conectar Telegram</span><span></span></a>
        <a class="side-link" href="${url("copiar-pegar.html")}"><span class="side-link__num">📋</span><span>Recetario copiar/pegar</span><span></span></a>
        <a class="side-link" href="${url("anexo-n8n.html")}"><span class="side-link__num">⚙</span><span>Anexo técnico</span><span></span></a>
        <a class="side-link" href="${url("modulos/11-ia-partner.html")}"><span class="side-link__num">✧</span><span>Bonus · IA Partner</span><span></span></a>
        <a class="side-link" href="${url("anexo-ia-partner.html")}"><span class="side-link__num">⌘</span><span>Anexo Claude Code</span><span></span></a>
        <a class="side-link" href="${url("proyecto.html")}"><span class="side-link__num">★</span><span>Proyecto final</span><span></span></a>
        <a class="side-link" href="${url("recursos.html")}"><span class="side-link__num">▤</span><span>Recursos y plantillas</span><span></span></a>
        <a class="side-link" href="${url("certificado.html")}"><span class="side-link__num">◎</span><span>Mi certificado</span><span></span></a>
      </div>
      <p class="sidebar__note"><b>Una vez por semana</b>90 minutos por clase. La tarea se hace antes de la próxima y se comparte en el grupo.</p>`;

    // Selector móvil
    const layout = $(".layout");
    if (layout && !$(".mobile-nav")) {
      const det = document.createElement("details");
      det.className = "mobile-nav";
      const current = MODULOS.find((m) => m.n === CURRENT);
      det.innerHTML = `
        <summary>${current ? `Módulo ${String(current.n).padStart(2, "0")} · ${current.titulo}` : "Ir a un módulo"}</summary>
        <ul class="side-list">${items}</ul>`;
      layout.insertBefore(det, layout.firstChild);
    }
  }

  function renderFooter() {
    const el = $("#footer");
    if (!el) return;
    el.className = "footer";
    el.innerHTML = `
      <div class="footer__inner">
        <div class="footer__brand">
          <a class="brand" href="${url("index.html")}" style="margin-bottom:12px">
            ${LOGO}
            <span class="brand__text"><span class="brand__name">Automatiza</span><span class="brand__tag">de 0 a 100 con IA</span></span>
          </a>
          <p>Un curso semanal para dueños de negocio que quieren que la IA trabaje de verdad. Caso de estudio: Vereda Café.</p>
        </div>
        <div>
          <h4>Curso</h4>
          <ul>
            <li><a href="${url("index.html#ruta")}">Los 10 módulos</a></li>
            <li><a href="${url("proyecto.html")}">Proyecto final</a></li>
            <li><a href="${url("certificado.html")}">Certificado</a></li>
          </ul>
        </div>
        <div>
          <h4>Material</h4>
          <ul>
            <li><a href="${url("recursos.html")}">Recursos y plantillas</a></li>
            <li><a href="${url("recursos.html#workflows")}">Workflows de n8n</a></li>
            <li><a href="${url("instructor.html")}">Guía del instructor</a></li>
            <li><a href="https://github.com/MetalabSA/curso_Automatizaciones" target="_blank" rel="noopener">Repositorio en GitHub</a></li>
          </ul>
        </div>
      </div>
      <div class="footer__bottom">
        <span>© ${new Date().getFullYear()} Curso Automatiza · Dictado por <strong>Leonardo Esperon</strong>.</span>
        <span>Hecho con HTML, CSS y JavaScript. Sin cookies, sin tracking. <button type="button" data-reset-progress>Reiniciar progreso</button></span>
      </div>`;
  }

  function updateProgressUI() {
    const pct = (doneCount() / TOTAL) * 100;
    $$(".ring").forEach((r) => {
      r.style.setProperty("--p", pct);
      const span = $("span", r);
      if (span) span.textContent = `${doneCount()}/${TOTAL}`;
    });
    $$(".ruta-item").forEach((item) => {
      const n = parseInt(item.dataset.module || "0", 10);
      if (!n) return;
      const abierto = moduloAbierto(n);
      item.classList.toggle("is-done", isDone(n));
      item.classList.toggle("is-locked", !abierto);
      let lock = $(".ruta-lock", item);
      if (!abierto) {
        const meta = $(".ruta-item__meta", item);
        if (meta) {
          if (!lock) {
            lock = document.createElement("span");
            lock.className = "badge badge--lock ruta-lock";
            meta.appendChild(lock);
          }
          lock.textContent = "🔒 " + fechaCorta(fechaDesbloqueo(n));
          item.title = "Se habilita el " + fechaLarga(fechaDesbloqueo(n));
        }
      } else if (lock) {
        lock.remove();
        item.removeAttribute("title");
      }
      const num = $(".ruta-item__num", item);
      if (num && isDone(n)) num.textContent = "✓";
    });
    renderCohorteStatus();
    $$(".side-link").forEach((link) => {
      const href = link.getAttribute("href") || "";
      const m = MODULOS.find((x) => href.indexOf(x.slug) !== -1);
      if (m) {
        const abierto = moduloAbierto(m.n);
        link.classList.toggle("is-locked", !abierto);
        if (!abierto) link.title = "Se habilita el " + fechaLarga(fechaDesbloqueo(m.n));
        else link.removeAttribute("title");
        const st = $(".side-link__state", link);
        if (st) st.textContent = !abierto ? "🔒" : (isDone(m.n) ? "✓" : "");
      }
    });
  }

  function renderCohorteStatus() {
    const el = $("#cohorte-status");
    if (!el) return;
    if (!cohorteActiva()) {
      el.hidden = true;
      el.innerHTML = "";
      return;
    }
    const abiertos = MODULOS.filter((m) => moduloAbierto(m.n)).length;
    const siguiente = MODULOS.find((m) => !moduloAbierto(m.n));
    const inicio = new Date(COHORTE.inicio);
    const antesDeArrancar = !isNaN(inicio.getTime()) && Date.now() < inicio.getTime();
    const enSemanaCero = !!COHORTE.incluirSemanaCero && !antesDeArrancar && !moduloAbierto(1);
    el.hidden = false;
    el.className = "cohorte-banner";
    if (antesDeArrancar) {
      el.innerHTML = `<span class="cohorte-banner__dot" aria-hidden="true"></span><div><strong>La cohorte arranca el ${fechaLarga(inicio)}</strong> con la Semana 0. Después se habilita un módulo por semana.</div>`;
    } else if (enSemanaCero) {
      el.innerHTML = `<span class="cohorte-banner__dot" aria-hidden="true"></span><div><strong>Semana 0 en curso.</strong> El módulo 01 se habilita el <b>${fechaLarga(fechaDesbloqueo(1))}</b>.</div>`;
    } else {
      el.innerHTML = siguiente
        ? `<span class="cohorte-banner__dot" aria-hidden="true"></span><div><strong>Cohorte en curso.</strong> ${abiertos} de ${TOTAL} módulos habilitados. El módulo ${String(siguiente.n).padStart(2, "0")} se habilita el <b>${fechaLarga(fechaDesbloqueo(siguiente.n))}</b>.</div>`
        : `<span class="cohorte-banner__dot" aria-hidden="true"></span><div><strong>Curso completo.</strong> Los 10 módulos están habilitados.</div>`;
    }
  }

  function initCohorte() {
    if (!CURRENT || moduloAbierto(CURRENT)) return;
    BLOQUEADO = true;
    const main = $("#contenido");
    if (!main) return;
    main.classList.add("is-locked");
    const previo = MODULOS.find((m) => m.n === CURRENT - 1);
    const fecha = fechaDesbloqueo(CURRENT);
    const screen = document.createElement("section");
    screen.className = "lock-screen";
    screen.innerHTML = `
      <div class="lock-screen__icon" aria-hidden="true">🔒</div>
      <p class="eyebrow" style="justify-content:center">Módulo ${String(CURRENT).padStart(2, "0")} · todavía no</p>
      <h1>Este módulo se habilita el <span class="lock-date">${fechaLarga(fecha)}</span></h1>
      <p class="lead">La cohorte avanza un módulo por semana. El material queda abierto después de la clase para practicar, pero el siguiente se habilita recién en la próxima fecha.</p>
      <div class="hero__actions" style="justify-content:center">
        <a class="btn btn--primary" href="${url("index.html#ruta")}">Ver la ruta</a>
        ${previo ? `<a class="btn btn--ghost" href="${url("modulos/" + previo.slug + ".html")}">Repasar el módulo ${String(previo.n).padStart(2, "0")}</a>` : ""}
      </div>
      <p class="lock-screen__note">¿Eres instructor? Agrega <code class="inline">?preview=1</code> a la URL para revisar este módulo antes de la clase.</p>`;
    main.prepend(screen);
  }

  /* ---------------------------------------------------------------------- *
   * 4. Quizzes
   * ---------------------------------------------------------------------- */
  function initQuizzes() {
    if (BLOQUEADO) return;
    $$(".quiz").forEach((quiz) => {
      const key = quiz.dataset.quiz || "m" + CURRENT;
      const qs = $$(".quiz-q", quiz);
      const saved = (state.quiz[key] && state.quiz[key].answers) || {};

      const total = qs.length;
      const progressEl = $(".quiz-progress", quiz);

      function correctCount() {
        return qs.filter((q) => q.classList.contains("is-correct")).length;
      }

      function refreshProgress() {
        if (progressEl) {
          progressEl.innerHTML = `<b>${correctCount()}</b> de ${total} correctas${correctCount() === total ? " · ¡quiz completo!" : ""}`;
        }
        const evt = new CustomEvent("curso:quiz", { detail: { key, correct: correctCount(), total } });
        quiz.dispatchEvent(evt);
        if (correctCount() === total) {
          const btn = $(".js-complete");
          if (btn) {
            btn.disabled = false;
            btn.classList.remove("is-disabled");
          }
          const status = $("[data-complete-status]");
          if (status && !isDone(CURRENT)) status.textContent = "Quiz aprobado. Ya puedes cerrar el módulo.";
        }
      }

      qs.forEach((q, qi) => {
        const opts = $$(".quiz-opt", q);
        const fb = $(".quiz-feedback", q);
        const explain = q.dataset.explain || "";
        const correct = q.dataset.correct;

        function markCorrect(opt) {
          q.classList.add("is-correct");
          opt.classList.add("is-correct");
          opts.forEach((o) => { o.disabled = true; });
          if (fb) {
            fb.className = "quiz-feedback is-visible is-ok";
            fb.innerHTML = `<strong>Correcto.</strong> ${explain}`;
          }
        }

        // Restaurar respuesta correcta guardada
        if (saved[qi] && saved[qi] === correct) {
          const opt = opts.find((o) => o.dataset.opt === correct);
          if (opt) markCorrect(opt);
        }

        opts.forEach((opt) => {
          opt.addEventListener("click", () => {
            if (q.classList.contains("is-correct")) return;
            opts.forEach((o) => o.classList.remove("is-wrong"));
            if (opt.dataset.opt === correct) {
              markCorrect(opt);
              state.quiz[key] = state.quiz[key] || { answers: {} };
              state.quiz[key].answers[qi] = correct;
              saveState();
              refreshProgress();
            } else {
              opt.classList.add("is-wrong");
              opt.disabled = true;
              if (fb) {
                fb.className = "quiz-feedback is-visible is-no";
                fb.innerHTML = "<strong>Todavía no.</strong> Vuelve a leer la opción y prueba de nuevo: puedes intentarlo las veces que quieras.";
              }
            }
          });
        });
      });

      const reset = $(".quiz-reset", quiz);
      if (reset) {
        reset.addEventListener("click", () => {
          qs.forEach((q) => {
            q.classList.remove("is-correct");
            $$(".quiz-opt", q).forEach((o) => {
              o.disabled = false;
              o.classList.remove("is-correct", "is-wrong");
            });
            const fb = $(".quiz-feedback", q);
            if (fb) { fb.className = "quiz-feedback"; fb.textContent = ""; }
          });
          state.quiz[key] = { answers: {} };
          saveState();
          refreshProgress();
          const btn = $(".js-complete");
          if (btn && !isDone(CURRENT)) btn.disabled = true;
        });
      }

      refreshProgress();
    });
  }

  /* ---------------------------------------------------------------------- *
   * 5. Tareas (checklists)
   * ---------------------------------------------------------------------- */
  function initTasks() {
    if (BLOQUEADO) return;
    $$('input[type="checkbox"][data-task]').forEach((cb) => {
      const id = cb.dataset.task;
      cb.checked = !!state.tareas[id];
      cb.addEventListener("change", () => {
        state.tareas[id] = cb.checked;
        saveState();
        updateTaskCounter(cb.closest(".task-box"));
      });
    });
    $$(".task-box").forEach(updateTaskCounter);
  }

  function updateTaskCounter(box) {
    if (!box) return;
    const cbs = $$('input[type="checkbox"][data-task]', box);
    if (!cbs.length) return;
    const done = cbs.filter((c) => c.checked).length;
    const el = $(".task-progress", box);
    if (el) {
      el.innerHTML = `${done} de ${cbs.length} pasos marcados${done === cbs.length ? " · tarea completa ✓" : ""}`;
    }
  }

  /* ---------------------------------------------------------------------- *
   * 6. Cierre de módulo y navegación
   * ---------------------------------------------------------------------- */
  function initComplete() {
    if (BLOQUEADO) return;
    const btn = $(".js-complete");
    if (!btn || !CURRENT) return;
    const status = $("[data-complete-status]");

    function paint() {
      const done = isDone(CURRENT);
      btn.textContent = done ? "Módulo completado ✓ (clic para desmarcar)" : "Marcar módulo como completado";
      btn.classList.toggle("is-done", done);
      if (status) {
        status.textContent = done
          ? "Listo: este módulo cuenta para tu certificado."
          : "Completa el quiz para habilitar este botón.";
        status.classList.toggle("is-done", done);
      }
    }

    // Estado inicial: habilitado si el quiz ya está completo o el módulo ya está cerrado
    const quiz = $(".quiz");
    const allCorrect = quiz ? $$(".quiz-q", quiz).every((q) => q.classList.contains("is-correct")) : true;
    if (allCorrect || isDone(CURRENT)) btn.disabled = false;
    paint();

    btn.addEventListener("click", () => {
      if (!isDone(CURRENT) && btn.disabled) return;
      const next = !isDone(CURRENT);
      setDone(CURRENT, next);
      paint();
      updateProgressUI();
      toast(next ? "Módulo cerrado. ¡Buen trabajo!" : "Módulo reabierto.");
    });

    document.addEventListener("curso:quiz", (e) => {
      if (e.detail && e.detail.correct === e.detail.total) {
        btn.disabled = false;
        if (!isDone(CURRENT) && status) status.textContent = "Quiz aprobado. Ya puedes cerrar el módulo.";
      }
    });
  }

  function initModNav() {
    if (BLOQUEADO) return;
    const el = $("#modnav");
    if (!el || !CURRENT) return;
    const prev = MODULOS.find((m) => m.n === CURRENT - 1);
    const next = MODULOS.find((m) => m.n === CURRENT + 1);
    let html = "";
    if (prev) {
      html += `<a href="${url("modulos/" + prev.slug + ".html")}"><span class="dir">← Módulo ${String(prev.n).padStart(2, "0")}</span><b>${prev.titulo}</b></a>`;
    } else {
      html += `<a href="${url("index.html#ruta")}"><span class="dir">← Volver</span><b>La ruta completa</b></a>`;
    }
    if (next) {
      html += `<a href="${url("modulos/" + next.slug + ".html")}"><span class="dir">Módulo ${String(next.n).padStart(2, "0")} →</span><b>${next.titulo}</b></a>`;
    } else {
      html += `<a href="${url("proyecto.html")}"><span class="dir">Siguiente →</span><b>Proyecto final</b></a>`;
    }
    el.innerHTML = html;
  }

  /* ---------------------------------------------------------------------- *
   * 7. Utilidades: copiar, toast
   * ---------------------------------------------------------------------- */
  let toastTimer;
  function toast(msg) {
    let el = $(".toast");
    if (!el) {
      el = document.createElement("div");
      el.className = "toast";
      el.setAttribute("role", "status");
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("is-visible"), 2200);
  }

  function initCopy() {
    $$(".copy").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const targetSel = btn.dataset.copy;
        const target = targetSel ? $(targetSel) : btn.closest(".code, .prompt") && $("code", btn.closest(".code, .prompt"));
        if (!target) return;
        const text = target.innerText;
        try {
          await navigator.clipboard.writeText(text);
        } catch (e) {
          const ta = document.createElement("textarea");
          ta.value = text;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand("copy"); } catch (err) { /* sin soporte */ }
          ta.remove();
        }
        const original = btn.textContent;
        btn.textContent = "Copiado ✓";
        btn.classList.add("is-done");
        setTimeout(() => { btn.textContent = original; btn.classList.remove("is-done"); }, 1600);
      });
    });
  }

  /* ---------------------------------------------------------------------- *
   * 8. Barra de lectura
   * ---------------------------------------------------------------------- */
  function initReadbar() {
    if (!CURRENT) return;
    const bar = document.createElement("div");
    bar.className = "readbar";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    const update = () => {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      bar.style.width = max > 0 ? (h.scrollTop / max) * 100 + "%" : "0%";
    };
    document.addEventListener("scroll", update, { passive: true });
    update();
  }

  /* ---------------------------------------------------------------------- *
   * 9. Landing: calculadora de ROI y filtros
   * ---------------------------------------------------------------------- */
  function initROI() {
    const form = $("#roi");
    if (!form) return;
    const hours = $("#roi-horas");
    const cost = $("#roi-costo");
    const pct = $("#roi-pct");
    const setup = $("#roi-setup");
    if (!hours || !cost || !pct || !setup) return;

    const fmt = (n) => "$" + new Intl.NumberFormat("es-AR", { maximumFractionDigits: 0 }).format(Math.round(n));

    function calc() {
      const h = Math.max(0, parseFloat(hours.value) || 0);
      const c = Math.max(0, parseFloat(cost.value) || 0);
      const p = Math.min(100, Math.max(0, parseFloat(pct.value) || 0));
      const s = Math.max(0, parseFloat(setup.value) || 0);

      const monthlyHours = h * 4.33 * (p / 100);
      const monthlySave = monthlyHours * c;
      const annual = monthlySave * 12;
      const invest = s * c;
      const payback = monthlySave > 0 ? invest / monthlySave : 0;

      $("#roi-pct-out").textContent = p + "%";
      $("#roi-horas-out").textContent = Math.round(monthlyHours) + " h";
      $("#roi-mes").textContent = fmt(monthlySave);
      $("#roi-anio").textContent = fmt(annual);
      $("#roi-inversion").textContent = fmt(invest);
      $("#roi-payback").textContent = monthlySave > 0 ? (payback < 1 ? "menos de 1 mes" : payback.toFixed(1) + " meses") : "—";
    }
    [hours, cost, pct, setup].forEach((el) => {
      if (el) el.addEventListener("input", calc);
    });
    calc();
  }

  function initDownloads() {
    $$('a[href$=".json"], a[href$=".csv"], a[href$=".md"]').forEach((a) => {
      if (!a.hasAttribute("target")) a.setAttribute("download", "");
    });
  }

  function initFilters() {
    const bar = $("[data-filter-bar]");
    if (!bar) return;
    const cards = $$("[data-tags]");
    bar.addEventListener("click", (e) => {
      const btn = e.target.closest("button[data-filter]");
      if (!btn) return;
      $$("button", bar).forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      const f = btn.dataset.filter;
      cards.forEach((card) => {
        const tags = card.dataset.tags.split(/\s+/);
        card.style.display = f === "todos" || tags.includes(f) ? "" : "none";
      });
    });
  }

  /* ---------------------------------------------------------------------- *
   * 10. Certificado
   * ---------------------------------------------------------------------- */
  function initCertificate() {
    const wrap = $("#certificado-app");
    if (!wrap) return;
    const nameInput = $("#cert-nombre");
    const renderName = () => {
      const n = (state.nombre || "").trim();
      $$("[data-cert-name]").forEach((el) => { el.textContent = n || "Tu nombre acá"; });
      $$("[data-cert-date]").forEach((el) => {
        el.textContent = new Date().toLocaleDateString("es-AR", { day: "2-digit", month: "long", year: "numeric" });
      });
      const code = $("#cert-code");
      if (code) {
        const base = (n || "vereda") + "|" + (state.inicio || "curso");
        let h = 0;
        for (let i = 0; i < base.length; i++) h = (h * 31 + base.charCodeAt(i)) >>> 0;
        code.textContent = "VA-" + h.toString(36).toUpperCase().slice(0, 8).padEnd(8, "0");
      }
    };
    if (nameInput) {
      nameInput.value = state.nombre || "";
      nameInput.addEventListener("input", () => {
        state.nombre = nameInput.value;
        saveState();
        renderName();
      });
    }
    renderName();

    const list = $("#cert-progress");
    if (list) {
      list.innerHTML = MODULOS.map((m) => `<li><span>${String(m.n).padStart(2, "0")} · ${m.titulo}</span><span class="${isDone(m.n) ? "ok" : ""}">${isDone(m.n) ? "✓ listo" : "pendiente"}</span></li>`).join("");
    }
    const locked = $("#cert-locked");
    const ready = $("#cert-ready");
    if (ready && locked) {
      const complete = doneCount() === TOTAL;
      locked.hidden = complete;
      ready.hidden = !complete;
    }
    const print = $("#cert-print");
    if (print) print.addEventListener("click", () => window.print());
  }

  /* ---------------------------------------------------------------------- *
   * 11. Arranque
   * ---------------------------------------------------------------------- */
  renderHeader();
  initMenu();
  renderSidebar();
  renderFooter();
  initCohorte();
  initQuizzes();
  initTasks();
  initComplete();
  initModNav();
  initCopy();
  initReadbar();
  initROI();
  initFilters();
  initDownloads();
  initCertificate();

  $$("[data-reset-progress]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const ok = window.confirm("¿Borrar todo tu progreso guardado en este navegador? Esta acción no se puede deshacer.");
      if (!ok) return;
      try { localStorage.removeItem(STORAGE_KEY); } catch (e) { /* sin storage */ }
      state = { ...defaultState };
      saveState();
      window.location.reload();
    });
  });

  updateProgressUI();
  document.addEventListener("curso:update", updateProgressUI);
})();
