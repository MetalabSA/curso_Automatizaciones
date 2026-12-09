# Brief de investigación — Curso "Automatizaciones e IA de 0 a 100"

*Relevado: 8-dic-2026. Fuentes oficiales prioritarias. USD salvo indicación. **verificar** = puede haber cambiado o no lo confirmé en fuente primaria.*

---

## 1. n8n — estado actual

- `stable`: **3.5.4** · `beta`: **3.6.0**. 3.x pasó a estable en **3.4.1 (26-nov-2026)**; releases menores casi semanales ([release notes](https://docs.n8n.io/changelog/release-notes), [changelog](https://docs.n8n.io/changelog/readme)).
- **Cambio crítico:** desde 3.0 el self-hosted **exige Docker**; no hay `npm`/`npx` ni paquete ejecutable. Instalación: `curl -fsSL https://get.n8n.io | sh` ([breaking changes](https://docs.n8n.io/changelog/v30-breaking-changes)). Esto invalida la mayoría de tutoriales 2024-25.
- **Nodos AI** usan **LangChain JS** como *cluster nodes*: raíz + sub-nodos (chat model, memory, tools, vector store, embeddings, loaders, retrievers, splitters) ([LangChain en n8n](https://docs.n8n.io/build/integrate-ai/langchain-in-n8n)).
- **AI Agent node**: el *agent type* está deprecado desde 1.82; todos son **Tools Agent**; la v1 desaparece en 3.0 ([doc](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent)).
- **Agents (Preview)**: artefacto nuevo y separado del AI Agent node — modelo + instrucciones + tools + knowledge base + canales (chat, Slack, Linear), schedules, sub-agentes, versiones y sesiones. Todos los planes Cloud; self-hosted desde 2.32.3 ([doc](https://docs.n8n.io/build/build-and-manage-agents)). 1 turno = 1 ejecución; workflow-tools y sub-agentes no cuentan aparte.
- **Sub-workflows**: `Execute Workflow` + `Execute Sub-workflow Trigger`. **No cuentan** para el límite mensual del plan ([doc](https://docs.n8n.io/build/flow-logic/break-workflows-into-smaller-parts)). Clave para presupuestar el curso.
- **Workflow como tool**: un agente invoca cualquier workflow como herramienta, con sus propias credenciales (Preview).
- **Web search built-in** para agentes (2.25.1): búsqueda nativa del proveedor o fallback Brave / SearXNG.
- **MCP**: *MCP Server Trigger* expone workflows como servidor MCP ([doc](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.mcptrigger)); *MCP Client* (paso) y *MCP Client Tool* (tool), con Bearer/header/OAuth2 ([doc](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.mcpclient)); **registro MCP con conexión en 1 clic** (Apify, Linear, monday, Notion, PostHog) ([doc](https://docs.n8n.io/build/integrate-ai/mcp-servers)).
- **HITL**: aprobación humana **a nivel de tool** (2.6) — `+` sobre la conexión agente→tool → *Add human review step*. Aplica también a MCP Client Tool y sub-workflows como tools ([doc](https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools)). Los `Send and Wait` (Slack, Telegram, WhatsApp, Gmail, Teams…) devuelven `respondedAt` ISO-8601 → auditoría automática.
- **Evaluation**: *light* (dataset + comparación visual) en todos los planes Cloud y en Registered Community/Business/Enterprise self-hosted; *metric-based* solo Cloud Pro/Enterprise y self-hosted Enterprise, con **1 workflow** en Starter/Registered ([light](https://docs.n8n.io/build/integrate-ai/test-and-improve-ai-workflows/run-quick-evaluations), [métricas](https://docs.n8n.io/build/integrate-ai/test-and-improve-ai-workflows/use-metrics-to-measure-quality)). LangSmith y OpenTelemetry en self-hosted.
- **Templates**: **14.144** ([n8n.io/workflows](https://n8n.io/workflows/)).

**Precios** ([pricing](https://n8n.io/pricing/)): Starter **20 €/mes** anual, 2.500 ejec. · Pro **50 €/mes**, 10.000 ejec., evals por métricas · Business **667 €/mes**, 40.000, solo self-hosted · Enterprise a consultar. Usuarios y workflows ilimitados; cobra por ejecución completa, no por paso. Duración máx.: 5 min (Starter) / 40 min (Pro+).

- **Trial Cloud**: **14 días**, features de Pro, **1.000 ejecuciones**, sin tarjeta ([doc](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial)).
- **Gateway credits** (Starter/Pro, 2.36+): modelos sin cuenta ni API key del proveedor, contra saldo prepago; **el trial los incluye** pero no se recargan hasta pagar ([doc](https://docs.n8n.io/deploy/use-n8n-cloud/gateway-credits)). Ideal para alumnos sin tarjeta.
- **Self-hosted Community: gratis para siempre**, sin tope de ejecuciones (pagás el servidor). **Registered Community** (gratis con email) suma folders, debug in editor y custom execution data ([comparativa](https://docs.n8n.io/deploy/host-n8n/community-edition-features)).
- **Licencia**: *Sustainable Use License* + *Enterprise License*, modelo **fair-code** (no open source): uso interno del negocio o personal/no comercial; redistribución solo gratuita y no comercial; no borrar avisos ([community license](https://docs.n8n.io/n8n-community-license/community-license), [LICENSE](https://github.com/n8n-io/n8n/blob/master/LICENSE.md)). Los alumnos pueden usarlo en su trabajo; **no** revenderlo ni ofrecerlo como SaaS sin acuerdo.
- **Gratis de verdad**: self-hosted Community con todos los nodos, AI Agent, MCP, HITL, sub-workflows, templates y light evals. **No existe plan free permanente en Cloud.**

---

## 2. Ecosistema de agentes

| Herramienta | Qué es | Conviene | Curva | ¿Intro? |
|---|---|---|---|---|
| **n8n** | Orquestador visual + nodos LangChain | Automatizar sistemas reales sin código | Baja-media | **Sí, eje** |
| **OpenAI Agents SDK** | SDK Python/TS con primitivas mínimas: Agents, Handoffs, Guardrails; sessions, HITL, tracing, MCP, *sandbox agents*, voz ([doc](https://openai.github.io/openai-agents-python/)) | Control del loop en código | Media | Módulo optativo |
| **Claude Agent SDK** | Corre el binario de **Claude Code** desde Python/TS: tools, agent loop, contexto, permissions, hooks, subagents, MCP, plugins ([doc](https://platform.claude.com/docs/en/agent-sdk/overview)) | Agentes que tocan archivos y shell; coding agents | Media-alta | Solo demo |
| **MCP** | Estándar cliente-servidor para conectar IA con datos y tools; spec **2026-07-28** ([intro](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)) | Siempre: el "USB-C" de la integración | **Muy baja** | **Sí, obligatorio** |
| **LangGraph** | Runtime *low-level* para agentes con estado; grafos de estado/nodos/aristas; v1 enfocada en estabilidad ([doc](https://docs.langchain.com/oss/python/langgraph/overview)) | Control fino, ciclos, persistencia | **Alta** | No |
| **CrewAI** | Open source multi-agente: **Crews** + **Flows**; v1.15.x ([doc](https://docs.crewai.com/)) | Prototipar equipos de agentes rápido | Media | Demo |

**Pedagogía:** n8n como herramienta + MCP como concepto transversal + OpenAI Agents SDK como puente al código. LangGraph y CrewAI, una diapositiva comparativa cada uno.

---

## 3. RAG y datos

**Pipeline:** loader → chunking → embeddings → vector store → retriever → prompt → respuesta con citas.

**Chunking** ([Pinecone](https://www.pinecone.io/learn/chunking-strategies/)): empezar por **fixed-size** e iterar; regla práctica: *si el chunk se entiende sin el contexto de alrededor, también le sirve al modelo*. `RecursiveCharacterTextSplitter` como punto medio (respeta párrafos y mantiene tamaño). Ojo: cada modelo de embeddings tiene su ventana; pasarse trunca y pierde información.

**Embeddings (por 1M tokens):** OpenAI `text-embedding-3-small` **$0.02**, `3-large` **$0.13** ([pricing](https://platform.openai.com/docs/pricing)); Gemini Embedding 2 ≈ **$0.20** con free tier (verificar modelo). Indexar 1.000 PDFs cuesta centavos: el gasto está en la generación.

| Vector store | Free | Pago | Cuándo |
|---|---|---|---|
| **Supabase (pgvector)** | $0, 500 MB DB; **se pausa tras 1 semana inactivo** | Pro **$25/mes** ([pricing](https://supabase.com/pricing)) | SQL + RAG en un lugar; mejor default |
| **Qdrant** | **Free forever**: 0.5 vCPU / 1 GB RAM / 4 GB + inferencia cloud gratis | Standard por uso ([pricing](https://qdrant.tech/pricing/)) | Mejor free tier; también OSS |
| **Chroma** | Cloud $0 + **$5 créditos**; OSS local `pip` | $2.50/GiB escrito, $0.33/GiB/mes; Team $250/mes ([pricing](https://www.trychroma.com/pricing)) | Prototipo local sin fricción |
| **Pinecone** | Free tier | Starter **$20/mes**; Enterprise desde $50/mes mínimo ([pricing](https://www.pinecone.io/pricing/)) | Producción managed |

n8n tiene nodos nativos para Supabase, Pinecone, Qdrant, Postgres pgvector, Oracle, más **Simple Vector Store** en memoria para demos.

---

## 4. Modelos y costos (por 1M tokens, standard)

**OpenAI** ([pricing](https://platform.openai.com/docs/pricing)): `gpt-6-luna` **$0.10/$0.50** · `gpt-6.1-terra` $1/$5 · `gpt-6.2-sol` $2/$10 · `gpt-6.2-astra` $8/$40 · anteriores: `gpt-5.4-mini` $0.375/$2.25, `gpt-5-nano` $0.025/$0.20. **Batch 50% off**; cached input hasta 10x más barato; contexto largo (>272K) duplica.

**Anthropic** ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)): **Haiku 5.5** $0.10/$0.50 (≤100K; $0.50/$2.50 si supera) · Haiku 4.5 $1/$5 · **Sonnet 5.5** $2/$10 · Sonnet 4.6 $3/$15 · **Opus 5.5** $4/$20 · Opus 5 y 4.8 $5/$25 · Fable/Mythos 5.2 $8/$40 (acceso restringido). **Batch 50% off**; cache hit 0.1x (0.05x en Opus/Sonnet 5.5).

**Google** ([pricing](https://ai.google.dev/gemini-api/docs/pricing)): **3.1 Flash-Lite** $0.25/$1.50 · **3.5 Flash-Lite** $0.30/$2.50 · **3.8 Flash** $0.75/$3.75 **hasta 31-dic-2026**, luego $1.50/$7.50 · Gemini 4 Carbon $4/$20, Neon $3/$15 — **sin free tier**.

**Free tiers:** Gemini 3.x Flash/Flash-Lite sí (límites RPM/TPM/RPD por proyecto, visibles en AI Studio — [rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)). OpenAI y Anthropic **sin free tier permanente de API** (créditos iniciales/promos; verificar). Alternativa $0: **Ollama** local.

**Para enseñar barato:** Gemini 3.1/3.5 **Flash-Lite** (free tier + $0.25/$1.50), o `gpt-6-luna` / `Haiku 5.5` a $0.10/$0.50. Modelos caros solo en una demo comparativa.

---

## 5. Hosting estático

| | Free | Límites | Drag & drop | Dominio | HTTPS |
|---|---|---|---|---|---|
| **GitHub Pages** | Sí (repo público) | 1 GB sitio, 100 GB/mes banda (soft), 10 builds/h (soft) ([doc](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)) | **No** (repo/Actions) | Sí | Sí |
| **Cloudflare Pages** | Sí | 500 builds/mes, 20.000 archivos, 25 MiB/archivo, **banda ilimitada** ([doc](https://developers.cloudflare.com/pages/platform/limits/)) | **Sí** | Sí | Sí |
| **Netlify** | Sí | Modelo nuevo por **créditos** (~300/mes); banda cambió ([pricing](https://www.netlify.com/pricing/)) — **verificar** | **Sí** (Drop) | Sí | Sí |
| **Vercel** | Hobby | 100 deploys/día, 100 builds/h, uso **no comercial** ([limits](https://vercel.com/docs/limits)) | Parcial — **verificar** | Sí | Sí |

**Recomendación:** Cloudflare Pages o Netlify Drop para alumnos sin git; GitHub Pages solo si el curso enseña git.

---

## 6. Buenas prácticas del HTML del curso

- **Vanilla JS, sin build**: un HTML + CSS + JS. Cero dependencias, render instantáneo. Evitá frameworks.
- **Progreso en `localStorage`**: namespace + esquema versionado (`curso.v1.mod3`) y `try/catch` (modo privado lanza excepción). Guardar vistas, quiz y última visita.
- **Trampa `file://`**: `fetch()` de JSON local falla por CORS si abren con doble clic. **Embebé los datos en JS** para que funcione offline.
- **Quizzes**: array de objetos en JS, feedback inmediato + explicación, reintento y puntaje persistido.
- **Navegación**: sidebar fija, prev/next, deep links `#hash`, atajo de teclado, botón "reiniciar progreso".
- **Accesibilidad**: HTML semántico, skip link, `:focus-visible`, `aria-live="polite"` en el feedback del quiz, contraste ≥4.5:1, `prefers-reduced-motion`.
- **Imprimible**: `@media print` que oculte nav/botones y `break-inside: avoid` en tarjetas y quizzes → el curso se lleva en PDF.
- **Sin backend**: estado en cliente; exportar progreso como JSON descargable (Blob).
- **Librerías solo si aportan**: highlight.js/Prism para código, Mermaid para diagramas de agentes. El resto, CSS puro.

---

## 7. Recursos gratuitos

**Oficiales n8n:** [templates](https://n8n.io/workflows/) (14.144) · [docs](https://docs.n8n.io/) (con `llms.txt`, versión `.md` de cada página y **MCP server de docs** en `https://docs.n8n.io/~gitbook/mcp`) · [YouTube @n8n-io](https://www.youtube.com/@n8n-io) (cursos beginner y advanced) · [foro](https://community.n8n.io/) · [Discord](https://discord.gg/n8n) (~91k) · [casos 2026](https://n8n.io/built-together-2026/).

**En español:**
- freeCodeCamp, curso de agentes de IA con n8n: https://www.youtube.com/@freecodecamp
- Omar Pumariega: https://www.youtube.com/@OmarPumariega
- Joseph N8N: https://www.youtube.com/@Joseph-N8N
- Rubin Automatizaciones (Skool gratis, 3.1k): https://www.youtube.com/@rubin.automatizaciones · https://www.skool.com/rubin-automatizaciones-ia-n8n-9701
- "n8n desde cero" (serie gratuita, 7-13 min/cap.): https://nacaia.com/blog/curso-n8n-gratis-espanol-n8n-desde-cero
- JavadexAI (automatización + APIs): https://www.youtube.com/@JavadexAI
- HolaMundo (Nicolás Schurmann) — curso de n8n de ~2 h, muy citado, pero **no pude verificar el handle** del canal: buscar "HolaMundo n8n" en YouTube.
- Discord "Automatizadores ES": https://disboard.org/es/server/1450127542966030359
- DataCamp *Fundamentos de n8n* (freemium): https://www.datacamp.com/es/tracks/n8n-fundamentals

**Otros:** [MCP](https://modelcontextprotocol.io/) y su [registry](https://registry.modelcontextprotocol.io/) · [LangChain Academy](https://academy.langchain.com/) (gratis) · [CrewAI](https://docs.crewai.com/).

---

## 8. Diez proyectos, de principiante a avanzado

**Sin código**
1. **Formulario → CRM + aviso**: Forms/Typeform → filtro → Sheets + email/Slack. Trigger, mapeo, condicionales.
2. **Resumen diario de emails**: Gmail trigger → agente clasifica y resume → digest 9 AM. Schedule, prompt, salida estructurada.
3. **Responder leads de WhatsApp**: trigger de WhatsApp Cloud → agente con FAQ → respuesta + escalado a humano. Webhooks + HITL.
4. **Publicación automática**: Sheet de ideas → LLM redacta → aprobación humana → publica. Patrón *draft → review → publish*.

**Poca configuración**
5. **RAG sobre PDFs**: Drive trigger → splitter → embeddings → Supabase pgvector → chat con citas. El proyecto estrella.
6. **Scraping + informe semanal**: HTTP Request/HTML Extract → LLM resume y compara → PDF por email. Errores y reintentos.
7. **Clasificador de tickets**: LLM con categoría y prioridad → ruteo + métricas en Sheet. Structured output y **light evals**.

**Con código o criterio avanzado**
8. **Agente de soporte con tools**: búsqueda en KB, estado de pedido (HTTP), creación de ticket + MCP Client al CRM. Tool calling, `$fromAI()`, permisos.
9. **Agente consumido vía MCP**: MCP Server Trigger exponiendo 3 workflows internos, consumidos desde Claude/ChatGPT/Cursor. El estándar y el diseño de contratos de tools.
10. **Multi-agente con aprobación y monitoreo**: orquestador → investigador (web search) → redactor → aprobación humana → publica, con evals por métricas, trazas y alertas de costo. El "100" del curso.

---

## Riesgos de diseño
- **n8n 3.x rompe tutoriales viejos**: Docker obligatorio, AI Agent v1 eliminada, Agent Builder como camino nuevo. Grabar sobre 3.5.x y avisar que los videos 2024-25 no aplican.
- **Precios de modelo cambian mes a mes**: dejarlos en un `costos.js` editable, no hardcodeados en el HTML.
- **Gemini 3.8 Flash sube el 1-ene-2027**: si el curso se dicta en 2027, ese ejemplo de costo ya no aplica.
- **Netlify migró a créditos**: verificar límites antes de recomendar.
