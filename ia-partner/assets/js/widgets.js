/* Simuladores del curso IA Partner. Se ejecutan solo si la página tiene el widget. */
(function () {
  "use strict";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => Array.from(document.querySelectorAll(s));
  const n = (id, def = 0) => {
    const el = document.getElementById(id);
    if (!el) return def;
    const v = parseFloat(el.value);
    return isNaN(v) ? def : v;
  };
  const fmt = (v) => "$" + new Intl.NumberFormat("es-AR", { maximumFractionDigits: 0 }).format(Math.round(v || 0));

  /* ---------- 1. Calculadora de fuga ---------- */
  function leak() {
    if (!$("#leak-clientes")) return;
    function calc() {
      const clientes = n("leak-clientes", 0);
      const ticket = n("leak-ticket", 0);
      const margen = n("leak-margen", 0);
      const perdidos = n("leak-perdidos", 0);
      const mes = perdidos * ticket * (margen / 100);
      $("#leak-mes").textContent = fmt(mes);
      $("#leak-anio").textContent = fmt(mes * 12);
      $("#leak-expl").textContent = `Con ${clientes} clientes activos y ${perdidos} que no repiten por mes, la fuga estimada es de ${fmt(mes)} al mes.`;
    }
    ["leak-clientes", "leak-ticket", "leak-margen", "leak-perdidos"].forEach((id) => {
      const el = document.getElementById(id); if (el) el.addEventListener("input", calc);
    });
    calc();
  }

  /* ---------- 2. Scorecard de nicho ---------- */
  function niche() {
    const items = $$('.niche-score input[type="range"]');
    if (!items.length) return;
    function calc() {
      let total = 0;
      items.forEach((r) => {
        total += Number(r.value);
        const label = document.getElementById(r.id + "-val");
        if (label) label.textContent = r.value + "/5";
      });
      const out = $("#niche-total"); if (out) out.textContent = total + "/25";
      const msg = $("#niche-msg");
      if (msg) {
        let text = "Puntaje bajo: probablemente no sea el mejor nicho para empezar. Busca uno con más acceso o más fuga.";
        if (total >= 20) text = "Nicho fuerte: hay acceso, fuga, frecuencia y aguante. Vale la pena hacer una entrevista de diagnóstico.";
        else if (total >= 14) text = "Nicho prometedor, pero le falta algo: revisa el criterio con menor puntaje antes de avanzar.";
        msg.textContent = text;
      }
    }
    items.forEach((r) => r.addEventListener("input", calc));
    calc();
  }

  /* ---------- 3. Constructor de oferta ---------- */
  function offer() {
    if (!$("#offer-out")) return;
    function calc() {
      const nicho = ($("#offer-niche") && $("#offer-niche").value.trim()) || "[nicho]";
      const piloto = ($("#offer-pilot") && $("#offer-pilot").value.trim()) || "[precio piloto]";
      const full = ($("#offer-full") && $("#offer-full").value.trim()) || "[precio proyecto]";
      const retainer = ($("#offer-retainer") && $("#offer-retainer").value.trim()) || "[precio mensual]";
      const metrica = ($("#offer-metric") && $("#offer-metric").value.trim()) || "[métrica]";
      $("#offer-out").innerText = `Propuesta IA Partner

Nicho: ${nicho}
Métrica base: ${metrica}

FASE 1 · PILOTO
Alcance: una unidad o un área, 30 días.
Inversión: ${piloto}.
Éxito: se cumple la métrica base.
Si no se cumple, no se avanza al proyecto completo.

FASE 2 · PROYECTO COMPLETO
Alcance: despliegue en toda la operación.
Inversión: ${full}.
Incluye integración, documentación y capacitación.

FASE 3 · MANTENIMIENTO
Inversión: ${retainer} por mes.
Incluye monitoreo, ajustes y reporte mensual.

Qué no incluye:
- [licencias o herramientas no listadas]
- [desarrollos fuera de alcance]
- [soporte fuera del horario acordado]`;
    }
    ["offer-niche", "offer-pilot", "offer-full", "offer-retainer", "offer-metric"].forEach((id) => {
      const el = document.getElementById(id); if (el) el.addEventListener("input", calc);
    });
    calc();
  }

  /* ---------- 4. Calculadora de precios y ROI ---------- */
  function roi() {
    if (!$("#roi-floor")) return;
    function calc() {
      const ahorro = n("roi-savings", 0);
      const horas = n("roi-hours", 0);
      const tarifa = n("roi-rate", 0);
      const tools = n("roi-tools", 0);
      const riesgo = n("roi-risk", 20);
      const margen = n("roi-margin", 30);
      const costo = horas * tarifa + tools;
      const piso = costo * (1 + riesgo / 100) * (1 + margen / 100);
      const techo = ahorro / 5;
      $("#roi-floor").textContent = fmt(piso);
      $("#roi-ceiling").textContent = fmt(techo);
      $("#roi-range").textContent = techo >= piso ? `${fmt(piso)} – ${fmt(techo)}` : "No hay rango viable";
      const alert = $("#roi-alert");
      if (alert) {
        alert.classList.toggle("is-visible", techo < piso);
        alert.textContent = techo < piso
          ? "El piso supera el techo: con estos supuestos el proyecto no cierra. Revisa horas, herramientas o el valor recuperado."
          : "El piso y el techo dejan un rango viable. El piloto debe quedar muy por debajo del techo.";
      }
    }
    ["roi-savings", "roi-hours", "roi-rate", "roi-tools", "roi-risk", "roi-margin"].forEach((id) => {
      const el = document.getElementById(id); if (el) el.addEventListener("input", calc);
    });
    calc();
  }

  /* ---------- 5. Constructor de contrato ---------- */
  function contract() {
    if (!$("#contract-out")) return;
    function calc() {
      const g = ($("#contract-goal") && $("#contract-goal").value.trim()) || "[objetivo]";
      const s = ($("#contract-scope") && $("#contract-scope").value.trim()) || "[alcance]";
      const t = ($("#contract-test") && $("#contract-test").value.trim()) || "[prueba de verificación]";
      const l = ($("#contract-limits") && $("#contract-limits").value.trim()) || "[límites y supuestos]";
      const f = ($("#contract-fail") && $("#contract-fail").value.trim()) || "[criterio de fracaso]";
      $("#contract-out").innerText = `# Contrato de tarea

OBJETIVO: ${g}

ALCANCE: ${s}

PRUEBA: ${t}

LÍMITES: ${l}

FRACASO: ${f}

Cierre: si la prueba no pasa, el agente se detiene y reporta el error.`;
    }
    ["contract-goal", "contract-scope", "contract-test", "contract-limits", "contract-fail"].forEach((id) => {
      const el = document.getElementById(id); if (el) el.addEventListener("input", calc);
    });
    calc();
  }

  /* ---------- 6. Plan de 90 días ---------- */
  function roadmap() {
    if (!$("#plan-out")) return;
    function calc() {
      const m1 = ($("#plan-m1") && $("#plan-m1").value.trim()) || "[3 quick wins]";
      const m2 = ($("#plan-m2") && $("#plan-m2").value.trim()) || "[datos, SOPs y documentación]";
      const m3 = ($("#plan-m3") && $("#plan-m3").value.trim()) || "[escalar y medir]";
      const metric = ($("#plan-metric") && $("#plan-metric").value.trim()) || "[métrica principal]";
      $("#plan-out").innerText = `Plan de 90 días

Días 1–30 · Quick wins
${m1}
Meta: una victoria medible y un caso de uso validado.

Días 31–60 · Fundamentos
${m2}
Meta: proceso documentado y datos ordenados.

Días 61–90 · Escala
${m3}
Meta: ${metric}.

Revisión semanal: qué se midió, qué se trabó y qué decisión sigue.`;
    }
    ["plan-m1", "plan-m2", "plan-m3", "plan-metric"].forEach((id) => {
      const el = document.getElementById(id); if (el) el.addEventListener("input", calc);
    });
    calc();
  }


  /* ---------- 7. Priorizador de fugas ---------- */
  function priority() {
    if (!$("#prio-out")) return;
    function calc() {
      const rows = [];
      for (let i = 1; i <= 3; i++) {
        const name = (document.getElementById(`prio-${i}-name`)?.value || `Fuga ${i}`).trim();
        const cost = parseFloat(document.getElementById(`prio-${i}-cost`)?.value || 0) || 0;
        const freq = parseFloat(document.getElementById(`prio-${i}-freq`)?.value || 1) || 1;
        const ease = parseFloat(document.getElementById(`prio-${i}-ease`)?.value || 1) || 1;
        rows.push({ name, cost, score: cost * freq * ease });
      }
      rows.sort((a, b) => b.score - a.score);
      const out = rows.map((r, i) => `${i + 1}. ${r.name} — ${fmt(r.cost)}/mes · puntaje ${Math.round(r.score).toLocaleString("es-AR")}`).join("\n");
      $("#prio-out").textContent = out || "Completa las tres filas.";
      const top = rows[0];
      const msg = $("#prio-msg");
      if (msg) msg.textContent = top ? `Empieza por “${top.name}”: es la fuga con mejor combinación de costo, frecuencia y facilidad.` : "";
    }
    ["1","2","3"].forEach((i) => ["name","cost","freq","ease"].forEach((k) => {
      const el = document.getElementById(`prio-${i}-${k}`); if (el) el.addEventListener("input", calc);
    }));
    calc();
  }

  leak(); niche(); offer(); roi(); contract(); roadmap(); priority();
})();
