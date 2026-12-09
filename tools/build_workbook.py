# -*- coding: utf-8 -*-
"""Genera el cuaderno de ejercicios en HTML y lo imprime a PDF con Chrome."""
import sys, html, subprocess, os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slides_content import DECKS

ROOT = Path(__file__).resolve().parent.parent
OUT_HTML = ROOT / "descargas" / "cuaderno-ejercicios.html"
OUT_PDF = ROOT / "descargas" / "cuaderno-ejercicios.pdf"
CHROME = Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-mac-arm64/chrome-headless-shell"
E = lambda s: html.escape(str(s), quote=False)

CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: Inter, Arial, sans-serif; color: #241a12; background: #fbf7f0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; padding: 17mm 16mm 17mm; position: relative; overflow: hidden; page-break-after: always; background: #fbf7f0; }
.page:last-child { page-break-after: auto; }
.page::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 3.2mm; background: #b6522e; }
.footer { position: absolute; left: 16mm; right: 16mm; bottom: 8mm; display: flex; justify-content: space-between; font-size: 7.2pt; color: #6b5a4b; border-top: 0.35pt solid #e8ddce; padding-top: 2.5mm; }
.eyebrow { font-size: 7.6pt; letter-spacing: .16em; text-transform: uppercase; color: #b6522e; font-weight: 700; margin: 0 0 4mm; }
h1 { font-family: Fraunces, Georgia, serif; font-size: 25pt; line-height: 1.05; margin: 0 0 3mm; letter-spacing: -.02em; font-weight: 600; }
h2 { font-family: Fraunces, Georgia, serif; font-size: 16pt; margin: 0 0 2mm; font-weight: 600; }
h3 { font-size: 10.5pt; margin: 0 0 1.5mm; text-transform: uppercase; letter-spacing: .08em; color: #8e3d20; }
p { font-size: 9.4pt; line-height: 1.5; margin: 0 0 2.5mm; color: #3a2e24; }
.small { font-size: 8pt; color: #6b5a4b; }
.rule { height: .6mm; width: 24mm; background: #b6522e; margin: 3mm 0 6mm; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 8mm; }
.three { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 5mm; }
.card { border: .35pt solid #e8ddce; border-radius: 3mm; padding: 5mm; background: #fff; }
.tint { background: #f4ecdf; border-color: #e8ddce; }
ul, ol { margin: 0 0 2mm; padding-left: 5mm; }
li { font-size: 9.2pt; line-height: 1.45; margin-bottom: 1.6mm; }
.tag { display: inline-block; font-size: 7pt; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; background: #f4ecdf; border: .35pt solid #e8ddce; border-radius: 99px; padding: 1mm 2.5mm; color: #6b5a4b; margin: 0 1mm 1mm 0; }
.kpi { font-family: Fraunces, Georgia, serif; font-size: 18pt; color: #b6522e; margin: 0 0 1mm; }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 3mm; }
th { text-align: left; font-size: 7.4pt; text-transform: uppercase; letter-spacing: .06em; color: #6b5a4b; border-bottom: .5pt solid #d8c8b4; padding: 1.6mm 1.5mm; }
td { font-size: 8.6pt; border-bottom: .35pt solid #e8ddce; padding: 1.8mm 1.5mm; vertical-align: top; }
.check { display: flex; gap: 2.5mm; align-items: flex-start; margin-bottom: 2.1mm; font-size: 9pt; line-height: 1.35; }
.box { flex: 0 0 auto; width: 3.4mm; height: 3.4mm; border: .5pt solid #8b7a68; border-radius: .5mm; margin-top: .6mm; background: #fff; }
.lines { margin-top: 3mm; }
.line { border-bottom: .35pt solid #d8c8b4; height: 8.2mm; }
.num { display: inline-flex; align-items: center; justify-content: center; width: 5mm; height: 5mm; border-radius: 50%; background: #b6522e; color: #fff; font-size: 7pt; font-weight: 700; margin-right: 2mm; }
.cover { background: #241a12; color: #fbf7f0; }
.cover::before { background: #d8a24a; width: 4mm; }
.cover h1 { color: #fff; font-size: 38pt; margin-top: 8mm; }
.cover .sub { color: #d9cbb8; font-size: 13pt; line-height: 1.4; max-width: 120mm; }
.cover .brand { color: #d8a24a; font-size: 8pt; letter-spacing: .18em; text-transform: uppercase; font-weight: 700; }
.cover .big { position: absolute; right: 16mm; bottom: 22mm; font-family: Fraunces, Georgia, serif; font-size: 64pt; color: rgba(216,162,74,.20); line-height: 1; }
.cover .bottom { position: absolute; left: 16mm; bottom: 18mm; font-size: 9pt; color: #d9cbb8; }
.cover .box2 { border: .4pt solid rgba(216,162,74,.5); padding: 5mm 6mm; width: 94mm; margin-top: 9mm; }
.cover .box2 b { color: #d8a24a; display: block; font-size: 7.4pt; letter-spacing: .12em; text-transform: uppercase; margin-bottom: 1.5mm; }
.cover .box2 span { color: #fbf7f0; font-size: 9pt; }
.plan td { height: 10.5mm; }
.notes .line { height: 8.8mm; }
.pb { page-break-before: always; }
.footer strong { color: #241a12; }
"""

def page(content, no, total, cls=""):
    return f'''<section class="page {cls}">{content}
<div class="footer"><span>Cuaderno de ejercicios · Curso Automatiza</span><span>Leonardo Esperon · {no:02d} / {total:02d}</span></div>
</section>'''

def checklist(items):
    return "".join(f'<div class="check"><span class="box"></span><span>{E(x)}</span></div>' for x in items)

def lines(n=6):
    return '<div class="lines">' + "".join('<div class="line"></div>' for _ in range(n)) + '</div>'

def cover(total):
    return f'''<section class="page cover">
<div class="big">0→100</div>
<p class="brand">Automatiza · Curso de automatización e IA</p>
<h1>Cuaderno<br>de ejercicios</h1>
<p class="sub">Semana 0 + 10 módulos + proyecto final.<br>Para usar en clase, practicar entre semanas y volver cuando lo necesites.</p>
<div class="box2"><b>Este cuaderno es tuyo</b><span>Escribe, tacha y vuelve. Las líneas y los checklists están para eso.</span></div>
<div class="bottom">Leonardo Esperon<br>Curso Automatiza · {total} páginas</div>
</section>'''

def index_page(decks, total, no):
    rows = []
    for d in decks:
        label = "Semana 0" if d["n"] == 0 else f"Módulo {d['n']:02d}"
        rows.append(f'<tr><td><b>{label}</b></td><td>{E(d["title"])}</td><td>{E(d["subtitle"])}</td></tr>')
    content = f'''<p class="eyebrow">Cómo usar este cuaderno</p>
<h1>Tu mapa de 11 semanas</h1>
<p>Este cuaderno acompaña al sitio del curso. Antes de cada clase, lee el módulo y completa la página de preparación. En clase, usa la página de demo para anotar. Después, haz la tarea y escribe tus resultados. Traelo a la próxima clase.</p>
<div class="two">
  <div class="card tint"><h3>Antes</h3><p>Lee el módulo y responde las tres preguntas de preparación. Llega con una duda concreta.</p></div>
  <div class="card"><h3>Después</h3><p>Haz la tarea, mide el antes y el después y anota qué te trabó. La práctica es la mitad del curso.</p></div>
</div>
<h2 style="margin-top:7mm">Contenido</h2>
<table><thead><tr><th>Semana</th><th>Tema</th><th>Foco</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<div class="card tint" style="margin-top:4mm"><b>Regla de oro:</b> ninguna automatización toca datos reales de clientes hasta que la probaste con datos ficticios y tienes una forma de apagarla.</div>'''
    return page(content, no, total)

def map_page(total, no):
    content = f'''<p class="eyebrow">Mapa del curso</p>
<h1>De 0 a 100, en 11 encuentros</h1>
<p>La primera semana es la Semana 0: ChatGPT para nivelar el lenguaje. Después, cada semana abre un módulo y deja el anterior abierto para practicar. El proyecto final integra todo.</p>
<table><thead><tr><th>#</th><th>Tema</th><th>Qué te llevas</th></tr></thead><tbody>
<tr><td>0</td><td>Quick wins con ChatGPT</td><td>Contexto, prompts y el techo del asistente.</td></tr>
<tr><td>1</td><td>Automatizar sin humo</td><td>Mapa regla/IA/agente + ROI + primer flujo.</td></tr>
<tr><td>2</td><td>n8n sin miedo</td><td>Tablero, fichas, Google y primer flujo.</td></tr>
<tr><td>3</td><td>IA que trabaja</td><td>Prompts, tokens y salidas confiables.</td></tr>
<tr><td>4</td><td>Tu negocio conectado</td><td>Sheets, Gmail, Docs y PDF.</td></tr>
<tr><td>5</td><td>Tu conocimiento disponible</td><td>RAG y respuestas con fuente.</td></tr>
<tr><td>6</td><td>Agentes</td><td>Tools, memoria y límites.</td></tr>
<tr><td>7</td><td>Agentes en producción</td><td>Canales, aprobaciones y métricas.</td></tr>
<tr><td>8</td><td>Orquesta</td><td>Subflujos, MCP y equipos.</td></tr>
<tr><td>9</td><td>Producción sin sustos</td><td>Seguridad, costos y alertas.</td></tr>
<tr><td>10</td><td>Escalar</td><td>Oferta, SOPs y plan de 90 días.</td></tr>
</tbody></table>
<h2 style="margin-top:5mm">Mi objetivo para estas 11 semanas</h2>
<p class="small">Escribe una tarea concreta de tu negocio que quieres dejar funcionando sola.</p>
{lines(3)}
<div class="two" style="margin-top:4mm">
<div class="card"><h3>Mi punto de partida</h3><p class="small">¿Qué hago hoy a mano y cuánto tiempo me lleva?</p>{lines(3)}</div>
<div class="card"><h3>Mi meta medible</h3><p class="small">¿Cuántas horas por mes quiero recuperar?</p>{lines(3)}</div>
</div>'''
    return page(content, no, total)

def planner_page(total, no):
    rows = []
    for d in DECKS:
        label = "Semana 0" if d["n"] == 0 else f"Módulo {d['n']:02d}"
        rows.append(f'<tr><td><b>{label}</b></td><td>{E(d["title"])}</td><td></td><td></td><td><span class="box" style="display:inline-block"></span></td></tr>')
    content = f'''<p class="eyebrow">Planificador</p>
<h1>Las 11 semanas</h1>
<p>Completa la fecha de cada encuentro y tilda cuando entregaste la tarea. Si faltas, el módulo queda abierto: recupéralo antes de la próxima.</p>
<table class="plan"><thead><tr><th>Semana</th><th>Módulo</th><th>Fecha</th><th>Tarea entregada</th><th>✓</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<div class="card tint" style="margin-top:4mm"><h3>Mi grupo</h3><p class="small">Compañero/a de práctica:</p>{lines(2)}<p class="small" style="margin-top:3mm">Canal para dudas:</p>{lines(1)}</div>
<div class="card" style="margin-top:4mm"><h3>Mi compromiso</h3><p>Voy a dedicar ______ minutos entre clases a practicar. Si me trabo más de 30 minutos, escribo en el grupo y sigo con otra parte.</p></div>'''
    return page(content, no, total)

def week_pages(d, no_a, no_b, total):
    label = "Semana 0" if d["n"] == 0 else f"Semana {d['week'].split()[-1]} · Módulo {d['n']:02d}"
    a = f'''<p class="eyebrow">{E(label)}</p>
<h1>{E(d["title"])}</h1>
<p style="font-size:11pt;color:#6b5a4b;margin-bottom:5mm">{E(d["subtitle"])}</p>
<div class="rule"></div>
<h3>En 3 minutos</h3>
<ul>{''.join(f'<li>{E(x)}</li>' for x in d["summary"])}</ul>
<h3 style="margin-top:5mm">Agenda de la clase</h3>
<table><tbody>{''.join(f'<tr><td style="width:18mm"><b>{E(t)}</b></td><td><b>{E(title)}</b><br><span class="small">{E(desc)}</span></td></tr>' for t,title,desc in d["agenda"])}</tbody></table>
<h3 style="margin-top:5mm">Ideas clave</h3>
<ul>{''.join(f'<li>{E(x)}</li>' for x in (d["concepts"][0]["bullets"][:2] + d["concepts"][1]["bullets"][:2]))}</ul>
<div class="card tint" style="margin-top:4mm"><h3>Antes de la clase</h3>{checklist(["Leí el módulo completo.","Tengo las cuentas y la planilla listas.","Traigo una tarea o duda concreta para practicar."])}</div>'''
    b = f'''<p class="eyebrow">{E(label)} · Práctica</p>
<h1>Demo y tarea</h1>
<h3>Demo en clase</h3>
<ol>{''.join(f'<li><b>{i:02d}</b> · {E(x)}</li>' for i,x in enumerate(d["demo"]["steps"],1))}</ol>
<h3 style="margin-top:4mm">Tarea de la semana</h3>
<ol>{''.join(f'<li>{E(x)}</li>' for x in d["task"]["steps"])}</ol>
<div class="card tint" style="margin-top:2mm"><b>Entregable:</b> {E(d["task"]["deliverable"])}</div>
<h3 style="margin-top:5mm">Mis notas y resultados</h3>
{lines(6)}
<div class="card" style="margin-top:3mm"><h3>Antes de la próxima</h3>{checklist(["Terminé la tarea.","Mide el antes y el después.","Anoté qué me trabó y qué aprendí."])}</div>'''
    return page(a, no_a, total) + page(b, no_b, total)

def project_pages(total, start):
    pages = []
    pages.append(page(f'''<p class="eyebrow">Semanas 12 y 13 · Proyecto final</p>
<h1>El gemelo digital de Vereda</h1>
<p>Integra todo en un solo sistema: lead → calificación → CRM → propuesta → onboarding → agente de soporte → reporte semanal.</p>
<div class="two" style="margin-top:5mm">
<div class="card"><h3>El encargo</h3><p class="small">Camila necesita dejar de ser el cuello de botella: responder, registrar, hacer seguimiento y avisar solo cuando haga falta que decida ella.</p></div>
<div class="card"><h3>Requisitos mínimos</h3><ul><li>Circuito completo con datos ficticios.</li><li>IA con salida estructurada y casos de prueba.</li><li>Aprobación humana antes de una acción sensible.</li><li>Error workflow, alerta y forma de apagarlo.</li><li>Tablero con horas, costo y ROI.</li></ul></div>
</div>
<h3 style="margin-top:6mm">Arquitectura en una página</h3>
<div class="three">
<div class="card"><b>Entrada</b><p class="small">Formulario / WhatsApp<br>Clasificación IA</p></div>
<div class="card"><b>CRM</b><p class="small">Cliente + propuesta<br>PDF + email</p></div>
<div class="card"><b>Soporte</b><p class="small">Agente + tools<br>Aprobación humana</p></div>
</div>
{lines(5)}
<div class="card tint" style="margin-top:3mm"><b>Regla:</b> nada toca clientes reales hasta tener 3 corridas con datos ficticios y un botón de apagado.</div>''', start, total))
    pages.append(page(f'''<p class="eyebrow">Proyecto final · Evaluación</p>
<h1>Rúbrica de 100 puntos</h1>
<table><thead><tr><th>Criterio</th><th>Pts</th><th>Qué se mira</th></tr></thead><tbody>
<tr><td><b>Automatización end-to-end</b></td><td><b>30</b></td><td>Funciona con datos ficticios, 3 corridas, sin pasos manuales no documentados.</td></tr>
<tr><td><b>Uso de IA con criterio</b></td><td><b>20</b></td><td>Salida estructurada, prompt versionado, casos de prueba y límites.</td></tr>
<tr><td><b>Robustez y seguridad</b></td><td><b>20</b></td><td>Errores, alertas, aprobación humana, permisos mínimos y plan de apagado.</td></tr>
<tr><td><b>Medición y ROI</b></td><td><b>15</b></td><td>Horas ahorradas, costo por corrida y retorno con supuestos claros.</td></tr>
<tr><td><b>Documentación y handover</b></td><td><b>10</b></td><td>Otra persona puede operar el sistema leyendo el manual.</td></tr>
<tr><td><b>Presentación</b></td><td><b>5</b></td><td>5 minutos, demo en vivo, problema → solución → números → próximo paso.</td></tr>
</tbody></table>
<p><b>Aprobación: 70/100.</b> Niveles: sobresaliente 90–105, sólido 80–89, aceptable 70–79.</p>
<h3 style="margin-top:6mm">Los 3 escenarios de la demo</h3>
{checklist(["Llega un lead nuevo: se clasifica, se registra y sale la propuesta.","El cliente pregunta por su pedido: el agente busca, responde o pide aprobación.","Algo falla: muestras la alerta, el reintento y cómo lo detectas."])}
<h3 style="margin-top:5mm">Notas de la presentación</h3>
{lines(6)}''', start+1, total))
    pages.append(page(f'''<p class="eyebrow">Proyecto final · Plan</p>
<h1>Mi plan de dos semanas</h1>
<table><thead><tr><th>Checkpoint</th><th>Qué hago</th><th>Fecha</th></tr></thead><tbody>
<tr><td><b>1 · Entrada y CRM</b></td><td>Formulario, clasificación IA y fila en el CRM.</td><td></td></tr>
<tr><td><b>2 · Propuesta</b></td><td>PDF desde plantilla, email y recordatorio.</td><td></td></tr>
<tr><td><b>3 · Agente</b></td><td>Dos tools, derivación y aprobación.</td><td></td></tr>
<tr><td><b>4 · Métricas</b></td><td>Reporte semanal, tablero y ensayo.</td><td></td></tr>
</tbody></table>
<h3 style="margin-top:5mm">Checklist de entrega</h3>
{checklist(["Formulario → clasificación → CRM, 3 corridas.","Propuesta PDF enviada por email.","Agente con 2 tools y derivación.","Aprobación humana probada.","Error workflow y alerta configurados.","Tablero con horas, costo y ROI.","Arquitectura y manual de operación.","Workflows exportados y presentación ensayada."])}
<h3 style="margin-top:4mm">Qué automatizaría después</h3>
{lines(4)}''', start+2, total))
    return "".join(pages)

def resources_pages(total, start):
    glossary = [
        ("Trigger","Lo que inicia un workflow: botón, horario, formulario o webhook."),
        ("Nodo","Pieza del flujo que hace una acción concreta."),
        ("Item","Elemento de la lista de datos que viaja entre nodos."),
        ("JSON","Formato de pares nombre-valor que usan los flujos."),
        ("API","Puerta para que dos sistemas hablen sin una persona."),
        ("Webhook","URL pública que recibe un aviso de otro sistema."),
        ("Credencial","Permiso guardado para acceder a una cuenta."),
        ("OAuth","Autorización sin compartir contraseña."),
        ("Token","Unidad de texto que cobra y procesa el modelo."),
        ("Embedding","Representación numérica de un texto para medir similitud."),
        ("Chunking","Partir documentos en fragmentos que se entiendan solos."),
        ("RAG","Recuperar documentos y responder con esa evidencia."),
        ("Vector store","Base que guarda embeddings para buscar por similitud."),
        ("Agente","IA que recibe un objetivo y decide qué tools usar."),
        ("Tool","Función que el agente puede pedir con parámetros."),
        ("MCP","Estándar para conectar IA con datos y herramientas."),
        ("HITL","Human in the loop: una persona aprueba o corrige."),
        ("Prompt injection","Contenido que intenta cambiar las instrucciones del sistema."),
        ("Evaluación","Medir la calidad de la IA con casos de prueba."),
        ("SOP","Procedimiento documentado para operar un proceso."),
    ]
    rows = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a,b in glossary)
    p1 = page(f'''<p class="eyebrow">Referencia</p>
<h1>Glosario</h1>
<p>Los 20 términos que más vas a escuchar. Si uno no te cierra, preguntalo en clase: el vocabulario se aprende usándolo.</p>
<table><tbody>{rows}</tbody></table>''', start, total)
    p2 = page(f'''<p class="eyebrow">Referencia</p>
<h1>Chuleta de n8n</h1>
<table><thead><tr><th>Qué quieres</th><th>Expresión</th></tr></thead><tbody>
<tr><td>Un campo del item</td><td><code>{{{{ $json.email }}}}</code></td></tr>
<tr><td>La fecha de hoy</td><td><code>{{{{ $now.toFormat('yyyy-MM-dd') }}}}</code></td></tr>
<tr><td>Un dato de otro nodo</td><td><code>{{{{ $('Nodo').item.json.campo }}}}</code></td></tr>
<tr><td>El primer item</td><td><code>{{{{ $item(0).json }}}}</code></td></tr>
<tr><td>Un parámetro para la IA</td><td><code>{{{{ $fromAI('campo', 'descripción', 'string') }}}}</code></td></tr>
<tr><td>El ID de la ejecución</td><td><code>{{{{ $execution.id }}}}</code></td></tr>
<tr><td>Si una condición se cumple</td><td><code>{{{{ $json.monto > 50000 }}}}</code></td></tr>
<tr><td>Texto en mayúsculas</td><td><code>{{{{ $json.nombre.toUpperCase() }}}}</code></td></tr>
</tbody></table>
<h3 style="margin-top:6mm">Mi checklist de producción</h3>
{checklist(["Credenciales fuera del prompt y del Sheet.","Permisos mínimos y cuenta dedicada.","Error workflow con alerta y dueño.","Backup exportado y restauración probada.","Costo por corrida medido.","Plan de apagado en menos de 1 minuto.","Documentación y handover.","Revisión mensual de accesos."])}
<div class="card tint" style="margin-top:4mm"><b>Regla:</b> si no puedes explicar qué hace el flujo en 30 segundos, todavía no está listo.</div>''', start+1, total)
    p3 = page(f'''<p class="eyebrow">Cierre</p>
<h1>Mi certificado y mis próximos pasos</h1>
<p>El certificado del sitio se habilita al completar los 10 módulos y aprobar sus quizzes. El proyecto final es la evaluación integradora y la pieza que te llevas para mostrar.</p>
<div class="two" style="margin-top:5mm">
<div class="card"><h3>Lo que aprendí</h3>{lines(5)}</div>
<div class="card"><h3>Lo que quiero automatizar después</h3>{lines(5)}</div>
</div>
<h3 style="margin-top:5mm">Mi próxima automatización</h3>
{lines(5)}
<div class="card tint" style="margin-top:4mm"><h3>Contacto</h3><p>Leonardo Esperon · Curso Automatiza<br>Sitio: metalabsa.github.io/curso_Automatizaciones</p></div>''', start+2, total)
    return p1+p2+p3

def build():
    total = 1 + 1 + 1 + 1 + len(DECKS)*2 + 3 + 3
    parts = [cover(total)]
    n = 2
    parts.append(index_page(DECKS, total, n)); n += 1
    parts.append(map_page(total, n)); n += 1
    parts.append(planner_page(total, n)); n += 1
    for d in DECKS:
        parts.append(week_pages(d, n, n+1, total)); n += 2
    parts.append(project_pages(total, n)); n += 3
    parts.append(resources_pages(total, n)); n += 3
    html_doc = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<title>Cuaderno de ejercicios · Curso Automatiza</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(parts)}</body></html>'''
    OUT_HTML.write_text(html_doc, encoding="utf-8")
    print("HTML:", OUT_HTML, "pages:", total)
    subprocess.run([str(CHROME), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT_PDF}", "--virtual-time-budget=8000",
                    OUT_HTML.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("PDF:", OUT_PDF)

if __name__ == "__main__":
    build()
