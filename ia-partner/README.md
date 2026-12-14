# IA Partner · Curso de estudio

Curso interactivo para estudiar el negocio de ser **IA Partner**: modelo, MAPA, nichos, oferta, precios, entrega, Claude Code y plan de 90 días.

Es un curso **separado** del curso principal de automatizaciones con n8n. No está enlazado desde su navegación y no forma parte de su certificado. Se publica en el mismo repositorio, en la ruta `/ia-partner/`, para poder estudiarlo desde el navegador.

## Contenido

- `index.html`: portada, ruta de 7 módulos y acceso al proyecto.
- `modulos/01-modelo.html` ... `07-plan.html`: módulos con teoría, ejemplos, simuladores, tareas y quiz.
- `proyecto.html`: proyecto final "Tu oferta de IA Partner".
- `recursos.html`: plantillas, glosario y fuente.
- `assets/css/curso.css`: identidad visual y estilos de los simuladores.
- `assets/js/curso.js`: navegación, progreso, quizzes, tareas y completado.
- `assets/js/widgets.js`: calculadora de fuga, priorizador, scorecard de nicho, constructor de oferta, calculadora de ROI, constructor de contrato y plan de 90 días.

## Simuladores

1. Módulo 1: calculadora de fuga (clientes × ticket × margen).
2. Módulo 2: priorizador de tres fugas (costo × frecuencia × facilidad).
3. Módulo 3: scorecard de nicho (cinco filtros) y constructor de oferta en tres fases.
4. Módulo 4: calculadora de piso, techo y ROI.
5. Módulo 5: checklist de piloto y reporte.
6. Módulo 6: constructor de contrato de tarea.
7. Módulo 7: constructor de plan de 90 días.

El progreso, las tareas y las respuestas de los quizzes se guardan en `localStorage` bajo la clave `ia-partner-v1`. No hay cuentas ni servidor.

## Fuente

Inspirado en ideas de **"Curso Definitivo de IA Partner en 8 horas"**, de Agustín Medina:  
<https://www.youtube.com/watch?v=BMbg9SvJuc8>

Los textos, ejemplos, simuladores y plantillas son adaptaciones propias. No es una transcripción ni una copia del curso original.

## Notas de implementación

- Los comandos y nombres de archivos de Claude Code (`/compact`, `/goal`, `/loop`, `CLAUDE.md`, `contract.md`, skills) pueden variar según la versión. El curso lo aclara en el módulo 6 y en recursos.
- Los rangos de precios y los casos son ilustrativos; no son asesoramiento financiero, legal ni impositivo.
- La sección de prospección incluye advertencias de cumplimiento legal y consentimiento. No se debe implementar correo masivo ni scraping sin base legal.
- Para publicar en GitHub Pages, el workflow principal copia la carpeta `ia-partner/` a `_site/`.

## Cómo estudiarlo

Un módulo por sesión. Leer, usar el simulador, hacer la tarea y responder el quiz. Al final, armar el proyecto con las plantillas de `recursos.html`.
