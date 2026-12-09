# Slides del curso

11 presentaciones editables (`.pptx`), una por encuentro: Semana 0 + 10 módulos.

- Formato 16:9, tipografía Georgia + Arial, paleta del sitio.
- Cada deck tiene 10 slides: portada, resumen, agenda, 2 conceptos, diagrama, demo, tarea, errores y cierre.
- Incluyen **notas del orador** con indicaciones para dictar.
- Se pueden abrir con PowerPoint, Keynote o Google Slides.

## Cómo usarlas

1. Abrí el deck del encuentro en PowerPoint o Google Slides.
2. Revisá las notas del orador antes de la clase.
3. Si cambiás un dato del curso, actualizá también el módulo HTML y el cuaderno.
4. Para proyectar sin editar, exportá a PDF desde tu suite.

## Mapa

| Archivo | Encuentro |
|---|---|
| `00-semana-0-chatgpt.pptx` | Semana 0 · Quick wins con ChatGPT |
| `01-automatizar-sin-humo.pptx` | Módulo 1 |
| `02-n8n-sin-miedo.pptx` | Módulo 2 |
| `03-ia-que-trabaja.pptx` | Módulo 3 |
| `04-tu-negocio-conectado.pptx` | Módulo 4 |
| `05-tu-conocimiento-disponible.pptx` | Módulo 5 |
| `06-agentes.pptx` | Módulo 6 |
| `07-agentes-en-produccion.pptx` | Módulo 7 |
| `08-orquesta.pptx` | Módulo 8 |
| `09-produccion-sin-sustos.pptx` | Módulo 9 |
| `10-escalar.pptx` | Módulo 10 |

## Regenerar

El contenido vive en `tools/slides_content.py` y el diseño en `tools/build_slides.py`.

```bash
python3 tools/build_slides.py
```
