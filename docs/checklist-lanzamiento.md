# Checklist de lanzamiento — Curso Automatiza

Documento de trabajo para Leonardo Esperon. No se publica en el sitio.

## Fase 0 · Decisiones (2–4 semanas antes)

- [ ] Definir a quién le hablás: dueño de PyME, emprendedor, equipo interno.
- [ ] Definir la promesa en una frase: “en 11 semanas tenés X automatizaciones funcionando”.
- [ ] Fecha de inicio, día, hora y sede (o Zoom).
- [ ] Duración: 11 encuentros (Semana 0 + 10 módulos) + proyecto final.
- [ ] Cupo: 8 a 15 personas (recomendado 12).
- [ ] Precio y qué incluye: clases, material, workflows, certificado, soporte.
- [ ] Política de reembolso y de recuperación de clases.
- [ ] Semana 0 obligatoria: Quick wins con ChatGPT antes de n8n.

## Fase 1 · Inscripción y cobro (3 semanas antes)

- [ ] Crear formulario de inscripción: nombre, email, WhatsApp, negocio, expectativa, experiencia previa.
- [ ] Definir medio de pago (Mercado Pago, Stripe, transferencia) y link.
- [ ] Armar mail de bienvenida con fecha, sede, materiales y grupo.
- [ ] Crear grupo de WhatsApp o Telegram con normas y calendario.
- [ ] Publicar la sección de inscripción en el sitio (falta: fecha, precio y link).
- [ ] Probar el circuito completo: form → pago → confirmación → grupo.

## Fase 2 · Materiales (2 semanas antes)

- [ ] Revisar el sitio publicado: `https://metalabsa.github.io/curso_Automatizaciones/`.
- [ ] Imprimir la guía del instructor y el checklist de cada clase.
- [ ] Descargar los 11 workflows y probarlos en n8n con datos ficticios.
- [ ] Preparar el Sheet maestro de Vereda y la carpeta de Drive.
- [ ] Grabar video de respaldo de las demos críticas.
- [ ] Preparar slides o el cuaderno de ejercicios si los vas a usar.
- [ ] Probar proyector, audio, internet y hotspot.

## Fase 3 · Cada semana

### Antes de la clase
- [ ] Habilitar el módulo de la semana (modo cohorte o publicación manual).
- [ ] Enviar recordatorio 24 h antes con el link del módulo.
- [ ] Revisar tareas entregadas y elegir 2 ejemplos para mostrar.

### Durante la clase
- [ ] 10′ repaso + victoria del grupo.
- [ ] 25′ concepto con ejemplos.
- [ ] 30′ demo en vivo (con un error provocado).
- [ ] 15′ taller y arranque de la tarea.
- [ ] 10′ cierre, tarea y próxima fecha.

### Después
- [ ] Enviar resumen + grabación + tarea.
- [ ] Responder dudas en el grupo.
- [ ] Registrar asistencia y entregas.
- [ ] Anotar qué funcionó y qué hay que ajustar.

## Fase 4 · Cierre (semanas 12 y 13)

- [ ] Presentaciones de proyecto final (5 min por alumno).
- [ ] Evaluar con la rúbrica de 100 puntos.
- [ ] Emitir certificados desde `certificado.html`.
- [ ] Encuesta final (NPS + qué cambiarías).
- [ ] Pedir 2–3 testimonios y permisos para usarlos.
- [ ] Publicar una vitrina de proyectos (con permiso).
- [ ] Decidir próxima cohorte y mejoras.

## Métricas para seguir

| Métrica | Meta inicial |
|---|---|
| Inscriptos | 10–12 |
| Asistencia promedio | > 80% |
| Tareas entregadas | > 60% |
| Módulos completados | > 70% |
| NPS | > 8 |
| Alumnos que quieren la segunda cohorte | > 30% |

## Riesgos típicos

- **Grupo heterogéneo:** usar parejas y un “tutor” por mesa; la Semana 0 nivela el lenguaje.
- **Se cae internet:** hotspot, video grabado y datos cargados.
- **Alumno trabado en n8n:** no resolverle todo; mostrar el panel de ejecución y el error.
- **Sobrecarga de contenido:** respetar los 90 minutos; la tarea es para después.
- **Expectativa mágica:** mostrar el semáforo regla → IA → agente en la clase 1.

## Para activar el modo cohorte

En `assets/js/curso.js`:

```js
const COHORTE = {
  activo: true,
  inicio: "2027-03-02T19:00:00-03:00", // fecha y hora de la Semana 0
  intervaloDias: 7,
  incluirSemanaCero: true
};
```

Revisar un módulo antes: agregar `?preview=1` a la URL.
