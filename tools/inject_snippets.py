# -*- coding: utf-8 -*-
"""Inyecta cajas de copiar y pegar en cada módulo, antes de la tarea."""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_recetario import SNIPPETS, snippet

ROOT = Path(__file__).resolve().parent.parent
BY_ID = {s["id"]: s for s in SNIPPETS}

MODULES = {
    "01-fundamentos.html": ["r-gasto-id", "r-fecha"],
    "03-ia-practica.html": ["r-json-clasifica", "r-prompt-clasifica", "r-extraer", "r-respuesta"],
    "04-google-workspace.html": ["r-buscar-cliente", "r-pdf", "r-link-drive", "r-seguimiento"],
    "05-rag.html": ["r-citas", "r-no-encontrado", "r-tool-rag"],
    "06-agentes.html": ["r-system-soporte", "r-tool", "r-fromai"],
    "07-agentes-produccion.html": ["r-session", "r-aprobacion", "r-derivacion"],
    "08-orquestacion.html": ["r-brief", "r-editor", "r-subflujo"],
    "09-produccion.html": ["r-alerta", "r-ultimas24", "r-costo"],
    "10-escalar.html": ["r-reporte", "r-pitch", "r-plan"],
}

def build_section(ids):
    boxes = "\n".join(snippet(BY_ID[i]) for i in ids)
    return f'''<!-- SNIPPETS:START -->
    <section class="section" id="copiar-pegar">
      <span class="section__kicker">Copiar y pegar</span>
      <h2>Fórmulas listas para esta clase</h2>
      <p>No hace falta entender la sintaxis. Copia la fórmula, pégala en el campo que dice “Dónde va” y cambia solo el nombre del nodo si no coincide. Son atajos para que el ejercicio funcione, no una clase de código.</p>
      {boxes}
      <div class="callout callout--tip">
        <p class="callout__title">¿Quieres entender qué hacen?</p>
        <p>Están explicadas en el <a href="../anexo-n8n.html">anexo técnico</a>. Si no, copia y pega: el objetivo de la clase es que el flujo funcione. Hay más recetas en el <a href="../copiar-pegar.html">recetario completo</a>.</p>
      </div>
    </section>
    <!-- SNIPPETS:END -->
'''

for name, ids in MODULES.items():
    path = ROOT / "modulos" / name
    html = path.read_text(encoding="utf-8")
    section = build_section(ids)
    if "<!-- SNIPPETS:START -->" in html:
        html = re.sub(r"<!-- SNIPPETS:START -->.*?<!-- SNIPPETS:END -->", section, html, flags=re.S)
    else:
        marker = '<section class="section task-box"'
        idx = html.find(marker)
        if idx == -1:
            print("SIN MARCADOR", name); continue
        html = html[:idx] + section + "\n    " + html[idx:]
    path.write_text(html, encoding="utf-8")
    print("OK", name, len(ids))
