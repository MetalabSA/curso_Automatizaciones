# Workflows de n8n — cómo usarlos

Once archivos listos para importar en **n8n 3.x**. Todos usan datos ficticios de Vereda Café, traen las credenciales vacías y una Sticky Note con lo que hay que reemplazar.

## Importar

1. En n8n: **Workflows → Create workflow → ⋯ → Import from file** (o arrastrá el `.json` al lienzo).
2. Abrí cada nodo con credencial vacía y conectá tu cuenta.
3. Reemplazá los placeholders: `PEGA_AQUI_EL_ID_DE_TU_PLANILLA`, `PEGA_AQUI_EL_ID_DE_LA_PLANTILLA_DE_PROPUESTA`, `tu@email.com`, IDs de carpetas.
4. Ejecutá con **Execute workflow** y datos de ejemplo. Recién después activá.
5. Si n8n pide “actualizar” un nodo al importar, aceptá: es normal entre versiones menores.

> Los archivos no incluyen claves ni tokens. No subas tus credenciales al repositorio.

## Qué hace cada uno

| Archivo | Módulo | Qué hace | Credenciales |
|---|---|---|---|
| `m01-gastos-a-sheets.json` | 1 | Registro manual de un gasto en Google Sheets. | Google Sheets |
| `m02-leads-form-a-crm.json` | 2 | Formulario → validación → CRM → email de bienvenida → aviso a mayoristas. | Google Sheets, Gmail |
| `m03-triaje-emails.json` | 3 | Gmail → clasificación en 5 categorías → registro → borradores de respuesta. | Gmail, OpenAI, Google Sheets |
| `m04-crm-propuesta.json` | 4 | Formulario → cliente → copia de plantilla → PDF → email → estado. | Google Sheets, Drive, Docs, Gmail |
| `m05-asistente-rag.json` | 5 | Carga la FAQ en un vector store y responde con citas. | OpenAI, (opcional Google Drive) |
| `m06-agente-soporte.json` | 6 | Agente con 3 tools: pedido, FAQ y escalado a humano. | OpenAI, Google Sheets, Gmail |
| `m07-agente-telegram.json` | 7 | Agente en Telegram con memoria y aprobación por email. | Telegram, OpenAI, Google Sheets, Gmail |
| `m08-equipo-contenido.json` | 8 | Tres agentes en serie: investiga, redacta y edita contenido. | OpenAI, Gmail |
| `m09-tablero-costos.json` | 9 | Lee gastos/ejecuciones, calcula y envía un resumen de costos. | Google Sheets, Gmail |
| `m10-reporte-semanal.json` | 10 | Métricas de pedidos y gastos → resumen ejecutivo por email. | Google Sheets, Gemini, Gmail |
| `proyecto-gemelo-digital.json` | Proyecto | Esqueleto del sistema completo, con notas de qué completar. | Todas las anteriores |

## Detalles que conviene saber

- **m02:** usa el Form Trigger de n8n y deja la rama de email inválido sin conectar para simplificar. Los encabezados de `Leads` están en la Sticky Note.
- **m03:** el **Text Classifier ya es un router**: devuelve una salida por categoría, por eso no hay Switch. La categoría de respaldo (`other`) evita perder correos raros.
- **m04:** la plantilla de Google Docs debe tener exactamente `{cliente}`, `{empresa}`, `{fecha}`, `{numero}`, `{servicio}`, `{presupuesto}`, `{detalle}`, `{ciudad}` y `{vendedor}`. El workflow no crea las filas de `Propuestas` ni `Seguimiento`: eso se agrega en la demo.
- **m05:** el **Simple Vector Store vive en la memoria de la instancia**. Ejecutá una vez la rama de carga (Manual Trigger) antes de usar el chat. No es persistente entre reinicios y todas las personas de la instancia pueden verlo: para producción, pasalo a Supabase/pgvector.
- **m07:** la aprobación usa Gmail **Send and Wait for Response**. Necesita `WEBHOOK_URL` pública (en Cloud funciona solo). El ejemplo manda **todas** las respuestas a aprobación para mostrar el mecanismo; en producción, agregá una condición para derivar solo los casos sensibles y poné un límite de espera.
- **m08:** son tres AI Agents en serie para que el archivo sea importable sin dependencias. La Sticky Note explica cómo convertirlo en sub-workflows con **Execute Sub-workflow Trigger** y exponerlo por **MCP**.
- **m09/m10:** los IDs de planilla y los emails son placeholders. Ajustá las hojas a los encabezados que aparecen en las notas.

## Prueba mínima antes de activar

1. Ejecutá con el botón **Execute workflow** y datos ficticios.
2. Revisá la pestaña **Executions**: que no haya errores y que los datos lleguen completos.
3. Probá un caso borde: email inválido, pedido inexistente, cliente nuevo.
4. Recién entonces activá el workflow.
5. Dejá una forma de apagarlo y un responsable con nombre.

Más contexto en [`recursos.html`](../recursos.html) y en el módulo correspondiente.
