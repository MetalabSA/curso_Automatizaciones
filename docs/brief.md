# Brief interno — Curso "Automatiza tu negocio: de 0 a 100 con IA"

Documento de trabajo para quien escriba o revise contenido. No se publica.

## 1. Qué es

Curso semanal de 10 módulos + proyecto final, para dueños de negocio y emprendedores de LATAM que quieren automatizar con n8n e IA. Se dicta 1 clase de 90 minutos por semana. El sitio HTML es el material del alumno, la guía del instructor y el sistema de progreso.

- **Promesa:** en 10 semanas pasás de "no sé por dónde empezar" a tener agentes de IA trabajando en tu negocio, con criterio de costos, riesgos y ROI.
- **Tono:** directo, cálido, sin humo, sin jerga innecesaria. Español neutro LATAM. Tuteo suave ("tu negocio", "vas a ver"). Evitar voseo rioplatense cerrado y evitar "vosotros".
- **Regla de oro:** cada concepto abstracto se aterriza con (a) un ejemplo del caso Vereda, (b) un ejemplo de otro rubro, (c) una acción concreta para el alumno.

## 2. Caso hilo conductor: Vereda Café

Tostadería de café de especialidad ficticia en Buenos Aires. 3 años, 4 personas:

- **Camila** — fundadora. Vive apagando incendios, quiere delegar en sistemas.
- **Tomás** — operaciones y logística. Maneja pedidos, stock y envíos.
- **Sofía** — marketing part-time. Contenido, redes e email.
- **Bruno** — barista y atención en mostrador.

Canales: web propia (Tiendanube), Instagram, WhatsApp Business, email. Vende online, suscripción mensual y mayorista a 8 cafeterías. Usa Google Workspace (Sheets, Gmail, Drive, Calendar) y un sistema de facturación aparte.

Dolores: leads de Instagram sin respuesta, "¿dónde está mi pedido?" todo el día, contenido irregular, presupuestos a mano, facturas de proveedores desordenadas, reportes que nadie lee, stock que se rompe en promociones.

**Base de datos simulada:** Google Sheets con pestañas `Leads`, `Pedidos`, `Clientes`, `Productos`, `Reseñas`, `Contenido`, `Gastos`, `Conversaciones`. Los datasets están en `/datos`.

Cada módulo incluye un bloque "En Vereda" (qué hace el negocio esa semana) y un bloque "Para tu negocio" (cómo adaptarlo).

## 3. Audiencia y nivel

Dueños de negocio y emprendedores. Muchos **no programan**. Algunos tienen ChatGPT pero nunca usaron una API. Tienen (o pueden crear) cuenta n8n Cloud de prueba, n8n self-hosted, Google Workspace, API key de OpenAI y/o Gemini. Hay que explicar la diferencia entre ChatGPT y API sin condescendencia.

Nivel: de cero a avanzado. Cada módulo asume el anterior. Los módulos 8-10 son "de 100".

## 4. Currícula

| # | Semana | Módulo | Tarea principal | Workflow |
|---|--------|--------|-----------------|----------|
| 1 | 1 | Automatizar sin humo: el mapa de 0 a 100 | Auditoría de 5 horas + primer flujo de gastos | `m01-gastos-a-sheets.json` |
| 2 | 2 | n8n sin miedo: tablero, Google y primer flujo | Capturador de leads (Form → Sheets → email) | `m02-leads-form-a-crm.json` |
| 3 | 3 | IA que trabaja: prompts, tokens y salidas confiables | Triaje de bandeja de entrada con clasificador | `m03-triaje-emails.json` |
| 4 | 4 | Tu negocio conectado: Google Workspace como sistema | CRM mínimo con propuesta en PDF y recordatorios | `m04-crm-propuesta.json` |
| 5 | 5 | Tu conocimiento disponible: RAG y asistentes | Cargar 10 documentos y medir precisión | `m05-asistente-rag.json` |
| 6 | 6 | Agentes: cuando la IA decide y actúa | Agente de soporte con 3 herramientas | `m06-agente-soporte.json` |
| 7 | 7 | Agentes en el mundo real: canales, memoria y aprobaciones | Agente 24/7 en Telegram con memoria y escalado | `m07-agente-telegram.json` |
| 8 | 8 | Orquesta: subflujos, MCP y equipos de agentes | Equipo de contenido semanal (investiga → escribe → revisa) | `m08-equipo-contenido.json` |
| 9 | 9 | Producción sin sustos: seguridad, costos y métricas | Auditoría de 30 puntos + tablero de ahorro | `m09-tablero-costos.json` |
| 10 | 10 | Escalar: de automatización a ventaja competitiva | Plan de 90 días + oferta vendible | `m10-reporte-semanal.json` |
| — | 11+ | Proyecto final: el gemelo digital de Vereda | Sistema end-to-end + presentación | `proyecto-gemelo-digital.json` |

### Detalle por módulo

**M1 — Automatizar sin humo.** Qué es automatizar; espectro regla → IA → agente; mitos ("la IA lo hace todo", "hay que programar", "es caro"); cuándo NO automatizar; anatomía trigger → dato → acción; costo/beneficio y ROI; tour de n8n; primer flujo. Tarea: auditoría de 5 tareas repetitivas + flujo manual → Google Sheets + cálculo de ahorro.

**M2 — n8n sin miedo.** Tablero, fichas, disparador/acción, credenciales de Google, mapeo con el mouse, prueba por ficha y lectura del panel de error. Demo: Form Trigger → Sheets → Gmail. Tarea: capturador con 3 pruebas. El detalle técnico (items/JSON, expresiones, IF/Switch/Merge, error workflows) pasa al **anexo opcional** `anexo-n8n.html` y se usa just-in-time en M4, M6 y M9. La conexión de Google tiene guía previa `google.html`.

**M3 — IA que trabaja.** Qué es un LLM sin matemática; tokens y costo; temperatura; system/user; few-shot; salida estructurada JSON; clasificar, extraer, resumir; alucinaciones y verificación; ChatGPT vs API; OpenAI y Gemini en n8n; evaluar con casos de prueba. Demo: clasificador de emails + extracción de pedido. Tarea: triaje de 20 emails, medir aciertos.

**M4 — Google Workspace como sistema.** Sheets como base de datos (estructura, IDs, upsert, límites), Gmail (labels, drafts, threads), Drive (subir/buscar/plantillas), Docs (generar PDF), Calendar, autenticación OAuth, cuotas. Demo: lead → propuesta PDF → email → recordatorio → seguimiento. Tarea: CRM mínimo de 3 estados.

**M5 — RAG.** Por qué RAG; embeddings; chunking; vector store; retrieval; citas; documentos que cambian; seguridad. n8n: Pinecone/Supabase/Simple Vector Store, embeddings OpenAI, Google Drive loader, AI Agent con tool de retrieval. Demo: "Vereda Responde" sobre políticas y catálogo. Tarea: 10 documentos, 20 preguntas, medir precisión.

**M6 — Agentes.** Del prompt al agente; objetivo, herramientas, memoria, loop; ReAct; tool calling; límites y guardrails; human-in-the-loop; costo por tarea; errores típicos (loop infinito, tool mal descripta, contexto sucio). n8n AI Agent + tools. Demo: soporte que busca pedido, responde FAQ y escala. Tarea: agente con 3 tools y 10 conversaciones de prueba.

**M7 — Agentes en producción.** Canales (Telegram, WhatsApp, email, web chat); sesiones y memoria (Window Buffer, Postgres); aprobaciones (Wait, Send and Wait); colas; rate limits; logs; evaluación y feedback; derivación a humano. Demo: agente en Telegram con memoria, aprobación y panel. Tarea: publicar agente con 2 aprobaciones y métricas.

**M8 — Orquestación.** Sub-workflows y reutilización; MCP (qué es, server/client en n8n, por qué importa); multiagente supervisor/especialistas; scraping y enrichment; batch; evaluación automatizada; costos. Demo: mesa de contenido semanal. Tarea: equipo de 2-3 agentes + subflujo reutilizable.

**M9 — Producción.** Credenciales y secretos; permisos mínimos; PII; prompt injection; backups y versionado; errores y alertas; observabilidad; costo por ejecución; ROI; documentación y handover; plan de incidentes. Demo: auditar Vereda y montar tablero de ahorro. Tarea: checklist de 30 puntos + dashboard + plan de incidentes.

**M10 — Escalar.** De automatización a ventaja; productizar servicios; precios; SOPs; capacitar al equipo; gobernanza; roadmap 90 días; ética y límites; próximos pasos. Demo: reporte semanal ejecutivo + plan. Tarea: plan de 90 días + una oferta vendible + pitch de 1 página.

**Proyecto final — Gemelo digital de Vereda.** Integra: intake de lead → calificación con IA → CRM → propuesta → onboarding → agente de soporte → reporte semanal. Rúbrica de 100 puntos, presentación de 5 minutos.

## 5. Identidad visual y sistema de diseño

- Paleta: espresso `#241A12`, crema `#FBF7F0`, papel `#FFFFFF`, terracota `#B6522E`, terracota oscuro `#8E3D20`, salvia `#5C7A58`, dorado `#D8A24A`, línea `#E8DDCE`, texto suave `#625244`.
- Tipografía: "Fraunces" para títulos (serif editorial), "Inter" para texto. Fallback Georgia/system-ui.
- Estética: editorial cálida, mucho aire, tarjetas con borde 1px y sombra suave, radios 14-18px, numeración grande, iconografía mínima (SVG o emoji puntual).
- Componentes y clases: ver `assets/css/curso.css` y `modulos/01-fundamentos.html` (referencia canónica). No inventar clases nuevas si existe una equivalente.
- Nada de frameworks ni build. HTML + CSS + JS vanilla. Debe funcionar abriendo el archivo y en GitHub Pages.

## 6. Estructura del sitio

```
index.html
modulos/01-fundamentos.html … 10-escalar.html
proyecto.html
recursos.html
instructor.html
certificado.html
assets/css/curso.css
assets/js/curso.js
assets/img/…
workflows/*.json
datos/*.csv, *.md
docs/brief.md (interno)
README.md
```

Cada módulo se genera con `<body data-page="modulo" data-module="N" data-root="../">`. El header, sidebar, footer, navegación anterior/siguiente y botón de completar se inyectan con JS. El contenido va dentro de `<main id="contenido" class="module">`.

## 7. Contrato de contenido por módulo

1. Hero: eyebrow "Módulo N · Semana N", H1, lead de 2 líneas, chips (duración, nivel, herramientas).
2. "En 3 minutos" — resumen ejecutivo en 4 bullets.
3. Objetivos — 3-5 bullets medibles.
4. Agenda de 90 minutos — tabla o timeline con tiempos.
5. Secciones de concepto (4-6), cada una con ejemplo real y bloque "En Vereda".
6. Demo guiada paso a paso (5-8 pasos), con snippets/JSON.
7. "Para tu negocio" — adaptación a otros rubros.
8. Tarea de la semana: objetivo, entregable, 4-6 pasos, checklist interactivo, criterio de éxito.
9. Solución en `<details class="solution">` (paso a paso, no solo el resultado).
10. Errores comunes (3-5).
11. Quiz de 5 preguntas con explicación.
12. Recursos (3-6 links) y glosario breve.
13. Cierre: qué viene la próxima semana.

Extensión objetivo: 1.800-2.800 palabras visibles por módulo. Nada de relleno; cada párrafo enseña algo.

## 8. Reglas de verificación

- Precios, versiones y features: verificar contra documentación oficial. Si no se pudo verificar, escribir "verificar al momento de dictar" y no inventar.
- Los workflows JSON deben importar en n8n sin errores de sintaxis; las credenciales quedan vacías a propósito.
- Todo link externo abre en pestaña nueva con `rel="noopener"`.
- Nunca prometer que la IA "siempre acierta". Enseñar medición y revisión humana.
- Español consistente, signos de apertura (¿ ¡), comillas angulares o latinas, sin anglicismos innecesarios (pero sí "workflow", "trigger", "prompt" con traducción la primera vez).
