# -*- coding: utf-8 -*-
"""Genera copiar-pegar.html: recetas listas para pegar en n8n."""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
E = lambda s: html.escape(str(s), quote=False)

SNIPPETS = [
    # M2
    {"id":"r-fecha","mod":"m2","modLabel":"M2 · n8n","title":"Fecha de hoy","what":"Pone la fecha en formato 2026-12-09.","where":"En un campo de texto","code":"{{ $now.toFormat('yyyy-MM-dd') }}"},
    {"id":"r-fecha-hora","mod":"m2","modLabel":"M2 · n8n","title":"Fecha y hora","what":"Pone fecha y hora en formato 2026-12-09 18:30.","where":"En un campo de texto","code":"{{ $now.toFormat('yyyy-MM-dd HH:mm') }}"},
    {"id":"r-id","mod":"m2","modLabel":"M2 · n8n","title":"ID único","what":"Genera un identificador distinto para cada registro.","where":"En la columna id_lead","code":"{{ 'LEAD-' + $now.toMillis() }}"},
    {"id":"r-email","mod":"m2","modLabel":"M2 · n8n","title":"Email limpio","what":"Pasa el email a minúsculas y le quita espacios.","where":"En la columna email","code":"{{ ($json.email || '').toLowerCase().trim() }}"},
    {"id":"r-nombre","mod":"m2","modLabel":"M2 · n8n","title":"Nombre sin espacios extra","what":"Limpia los espacios del nombre.","where":"En la columna nombre","code":"{{ ($json.nombre || '').trim() }}"},
    {"id":"r-asunto","mod":"m2","modLabel":"M2 · n8n","title":"Asunto con el nombre","what":"Usa el nombre que llegó en el formulario.","where":"En el asunto de Gmail","code":"Bienvenido a Vereda, {{ $('Formulario').item.json.nombre }}","hint":"Cambiá <code>Formulario</code> por el nombre exacto de tu nodo."},
    {"id":"r-validar","mod":"m2","modLabel":"M2 · n8n","title":"Validar email","what":"Devuelve verdadero si el email parece válido.","where":"En la condición de un IF","code":"{{ /^[^@\\s]+@[^@\\s]+\\.[a-zA-Z]{2,}$/.test($json.email || '') }}"},
    {"id":"r-mayorista","mod":"m2","modLabel":"M2 · n8n","title":"Filtrar mayoristas","what":"Deja pasar solo los leads que marcaron “mayorista”.","where":"En la condición de un IF","code":"{{ $json.interes === 'mayorista' }}"},
    {"id":"r-monto","mod":"m2","modLabel":"M2 · n8n","title":"Filtrar por monto","what":"Deja pasar solo los gastos de más de 50.000.","where":"En la condición de un IF","code":"{{ Number($json.monto) > 50000 }}"},
    {"id":"r-texto","mod":"m2","modLabel":"M2 · n8n","title":"Filtrar por palabra","what":"Detecta si el mensaje menciona “devolución”.","where":"En la condición de un IF","code":"{{ ($json.mensaje || '').toLowerCase().includes('devolución') }}"},
    # M3
    {"id":"r-json-clasifica","mod":"m3","modLabel":"M3 · IA","title":"JSON de clasificación","what":"Contrato de salida para clasificar un correo.","where":"En el prompt del modelo","code":'{"categoria": "envio|devolucion|venta|mayorista|spam", "urgencia": "alta|media|baja", "pedido": "VC-2026-0000 o vacío"}'},
    {"id":"r-prompt-clasifica","mod":"m3","modLabel":"M3 · IA","title":"Prompt clasificador","what":"Clasifica un correo con categorías cerradas.","where":"En Basic LLM Chain o AI Agent","code":"Clasificá el siguiente correo en una de estas categorías: envío, devolución, venta, mayorista o spam.\nDevolvé SOLO un JSON con las claves: categoria, urgencia (alta/media/baja), pedido (código VC-2026-0000 o vacío) y resumen (máximo 20 palabras).\nSi no estás seguro, usá categoria \"spam\" y urgencia \"baja\".\n\nCorreo:\n{{ $json.cuerpo }}"},
    {"id":"r-extraer","mod":"m3","modLabel":"M3 · IA","title":"Extraer datos de un pedido","what":"Saca número, producto y fecha de un correo.","where":"En un Information Extractor","code":'{"pedido": "VC-2026-0000", "producto": "texto", "fecha_compra": "YYYY-MM-DD", "importe": "número"}'},
    {"id":"r-resumen","mod":"m3","modLabel":"M3 · IA","title":"Resumen en 3 bullets","what":"Resume un hilo o documento en tres puntos.","where":"En un Basic LLM Chain","code":"Resumí el siguiente texto en 3 bullets de máximo 15 palabras cada uno.\nNo inventes datos. Si algo no está en el texto, no lo agregues.\n\nTexto:\n{{ $json.texto }}"},
    # M4
    {"id":"r-buscar-cliente","mod":"m4","modLabel":"M4 · Google","title":"Buscar cliente por email","what":"Usa el email del formulario para buscar la fila.","where":"En el filtro de Google Sheets","code":"{{ $('Formulario').item.json.email.toLowerCase().trim() }}"},
    {"id":"r-pdf","mod":"m4","modLabel":"M4 · Google","title":"Nombre del PDF","what":"Arma un nombre claro para la propuesta.","where":"En el nombre del archivo de Drive","code":"Propuesta {{ $('Armar propuesta').item.json.numero }} · {{ $('Armar propuesta').item.json.empresa }}.pdf"},
    {"id":"r-link-drive","mod":"m4","modLabel":"M4 · Google","title":"Link de Drive","what":"Toma el link del archivo que acabas de subir.","where":"En el cuerpo del correo","code":"{{ $('Subir a Drive').item.json.webViewLink }}"},
    # M5
    {"id":"r-citas","mod":"m5","modLabel":"M5 · RAG","title":"Respuesta con citas","what":"Obliga al asistente a citar el documento.","where":"En el system prompt del agente","code":"Respondé solo con la información de los documentos recuperados.\nCitá la fuente entre corchetes: [FAQ], [Catálogo] o [Políticas].\nSi la respuesta no está en los documentos, decí: \"Eso no está en la información que tengo\".\nNo inventes precios, plazos ni stock."},
    {"id":"r-no-encontrado","mod":"m5","modLabel":"M5 · RAG","title":"Si no encuentra, deriva","what":"Cierra la respuesta sin inventar.","where":"En el prompt del asistente","code":"Si no encontrás el dato en la documentación, respondé exactamente:\n\"No tengo ese dato en la información cargada. Te derivo con una persona del equipo.\"\nNo intentes adivinar."},
    # M6/M7
    {"id":"r-system-soporte","mod":"m6","modLabel":"M6 · Agentes","title":"System prompt de soporte","what":"Define objetivo, límites y derivación.","where":"En el AI Agent","code":"Sos el agente de soporte de Vereda Café. Respondés en español LATAM, breve y cálido.\nUsá las herramientas antes de responder. No inventes estados de pedido.\nSi hay enojo, dinero de por medio o dos intentos fallidos, derivá a una persona.\nNo pidas datos de tarjeta ni contraseñas. Máximo 100 palabras."},
    {"id":"r-tool","mod":"m6","modLabel":"M6 · Agentes","title":"Descripción de una tool","what":"Le dice al agente cuándo y cómo usar la herramienta.","where":"En la descripción de la tool","code":"Busca un pedido por su código (formato VC-2026-0000).\nUsala cuando el cliente pregunte por su envío o estado.\nDevuelve estado, fecha estimada, transportista y link de seguimiento.\nSi no encuentra el pedido, devuelve encontrado: false."},
    {"id":"r-session","mod":"m7","modLabel":"M7 · Producción","title":"Session key de Telegram","what":"Separa la memoria de cada chat.","where":"En la memoria del agente","code":"{{ $('Telegram Trigger').item.json.message.chat.id }}"},
    {"id":"r-aprobacion","mod":"m7","modLabel":"M7 · Producción","title":"Aprobar solo lo caro","what":"Pide aprobación humana si el monto supera 50.000.","where":"En la condición del IF","code":"{{ Number($json.monto) > 50000 }}"},
    # M9
    {"id":"r-alerta","mod":"m9","modLabel":"M9 · Producción","title":"Mensaje de alerta","what":"Avisa qué flujo falló y a qué hora.","where":"En el Error Trigger","code":"El flujo {{ $json.workflow.name }} falló a las {{ $now.toFormat('HH:mm') }}.\nError: {{ $json.execution.error.message }}"},
    {"id":"r-ultimas24","mod":"m9","modLabel":"M9 · Producción","title":"Filtrar últimas 24 horas","what":"Deja pasar solo los registros del último día.","where":"En la condición de un IF","code":"{{ $now.minus({ hours: 24 }).toMillis() < new Date($json.fecha).getTime() }}"},
]

FILTERS = [("todos","Todos"),("m2","M2 · n8n"),("m3","M3 · IA"),("m4","M4 · Google"),("m5","M5 · RAG"),("m6","M6 · Agentes"),("m7","M7 · Producción"),("m9","M9 · Producción")]

def snippet(s):
    hint = f'<p class="snippet__hint">{s["hint"]}</p>' if s.get("hint") else ""
    return f'''<article class="snippet" data-tags="{s["mod"]}">
  <div class="snippet__head">
    <span class="snippet__label">Copiar y pegar · {E(s["modLabel"])}</span>
    <span class="snippet__where">{E(s["where"])}</span>
    <button type="button" class="copy" data-copy="#{s["id"]}">Copiar</button>
  </div>
  <div class="snippet__body">
    <p class="snippet__what"><strong>{E(s["title"])}:</strong> {E(s["what"])}</p>
    <pre><code id="{s["id"]}">{E(s["code"])}</code></pre>
    {hint}
  </div>
</article>'''

def build():
    filters = "".join(f'<button type="button" data-filter="{k}" class="{"is-active" if k=="todos" else ""}">{E(v)}</button>' for k,v in FILTERS)
    body = "\n".join(snippet(s) for s in SNIPPETS)
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recetario de copiar y pegar — Curso Automatiza</title>
<meta name="description" content="Fórmulas, filtros, JSON y prompts listos para copiar y pegar en n8n. Sin explicación técnica, para que el ejercicio funcione.">
<meta name="theme-color" content="#fbf7f0">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,700;1,9..144,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/curso.css">
<script defer src="assets/js/curso.js"></script>
</head>
<body data-page="recetario" data-root=".">
<a class="skip" href="#contenido">Saltar al contenido</a>
<header id="topbar"></header>

<main id="contenido" class="module" style="margin:0 auto;padding:40px 24px 80px">
  <section class="module-hero">
    <p class="eyebrow">Recursos · Copiar y pegar</p>
    <h1>Recetario de fórmulas</h1>
    <p class="lead">Fórmulas, filtros, JSON y prompts listos para pegar en n8n. No hace falta entender la sintaxis: copiás, pegás y seguís con el ejercicio.</p>
    <ul class="chips">
      <li class="chip chip--terra">📋 26 recetas</li>
      <li class="chip">⚡ Sin explicación técnica</li>
      <li class="chip">🧩 M2 a M9</li>
      <li class="chip chip--salvia">Para cuando te trabás</li>
    </ul>
  </section>

  <section class="section">
    <div class="callout callout--tip">
      <p class="callout__title">Cómo se usa</p>
      <p>1) Buscá la receta por módulo. 2) Copiá con el botón. 3) Pegala en el campo que dice “Dónde va”. 4) Cambiá solo lo que está entre corchetes o el nombre del nodo. 5) Seguí con el ejercicio. Si querés entender por qué funciona, está en el <a href="anexo-n8n.html">anexo técnico</a>.</p>
    </div>

    <div class="filter-bar" data-filter-bar>
      {filters}
    </div>

    <div class="recetario-intro">
      <p class="small">Las recetas usan datos de ejemplo de Vereda Café. Reemplazá los nombres de nodos por los tuyos. Los prompts están en español LATAM y podés adaptarlos a tu negocio.</p>
    </div>

    {body}

    <div class="callout callout--info">
      <p class="callout__title">Si no sabés dónde pegar</p>
      <p>En n8n, el campo que acepta una fórmula tiene el ícono <code class="inline">{{ }}</code> o la opción <em>Expression</em>. Los prompts van en el campo <em>Prompt</em> o <em>System message</em> del nodo de IA. Los JSON van en el campo de salida estructurada o en el prompt, según el nodo.</p>
    </div>
  </section>
</main>

<footer id="footer"></footer>
</body>
</html>'''
    out = ROOT / "copiar-pegar.html"
    out.write_text(doc, encoding="utf-8")
    print("OK", out, len(SNIPPETS), "recetas")

if __name__ == "__main__":
    build()
