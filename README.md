# Automatiza tu negocio: de 0 a 100 con IA

**Curso dictado por Leonardo Esperon** · [Sitio publicado](https://metalabsa.github.io/curso_Automatizaciones/) · [Repositorio](https://github.com/MetalabSA/curso_Automatizaciones)

Curso semanal de **Semana 0 + 10 módulos + proyecto final** para dueños de negocio y emprendedores que quieren automatizar con n8n e IA. Este repositorio contiene el sitio completo: material del alumno, quizzes, progreso, workflows importables, datasets, guía del instructor y certificado.

- **Caso de estudio:** Vereda Café (negocio ficticio).
- **Formato:** 11 encuentros de 90 minutos, uno por semana, más el proyecto final. Tarea entre clases.
- **Nivel:** de cero a avanzado. No requiere programar.
- **Stack:** n8n, Google Workspace, OpenAI / Gemini, Telegram, MCP.
- **Sitio:** HTML + CSS + JavaScript vanilla. Sin build, sin backend, sin cookies.

---

## 1. Ver el curso en tu computadora

No hace falta instalar nada para leerlo: abrí `index.html` con doble clic.

Para que el progreso, los quizzes y el certificado funcionen igual que en el sitio publicado, conviene servirlo por HTTP:

```bash
# desde la carpeta del proyecto
python3 -m http.server 8000
# abrir http://localhost:8000
```

o usá el script incluido:

```bash
./servir.sh
```

> El progreso se guarda en `localStorage` del navegador. Si abrís el sitio en otro dispositivo o borrás los datos del navegador, el avance no se sincroniza. No hay cuentas ni servidor.

---

## 2. Estructura

```
index.html                  Portada, ruta de módulos y calculadora de ROI
robots.txt / sitemap.xml    Indexación y mapa del sitio
empezar.html                Módulo 0: puesta a punto de cuentas y credenciales
quick-wins.html             Semana 0 obligatoria: tres quick wins con ChatGPT
google.html                 Guía para conectar Sheets, Gmail, Drive, Docs y Calendar
telegram.html               Mini guía: bot, credencial y chat ID
anexo-n8n.html              Anexo opcional: items, JSON, expresiones, IF/Merge y errores
anexo-ia-partner.html       Anexo avanzado: Claude Code, contexto, CLAUDE.md, skills, MCP y multiagentes
modulos/11-ia-partner.html  Bonus: modelo IA Partner, MAPA, oferta en 3 fases y precios
copiar-pegar.html           Recetario de 42 fórmulas, filtros, JSON y prompts
slides/                     11 presentaciones PPTX (Semana 0 + 10 módulos)
descargas/                  Cuaderno de ejercicios PDF y ZIP de slides
modulos/01-fundamentos.html … 10-escalar.html
proyecto.html               Proyecto final + rúbrica de 100 puntos
recursos.html               Workflows, datasets, prompts, chuletas y glosario
instructor.html             Guía para dictar, clase por clase
certificado.html            Certificado imprimible (se desbloquea con 10 módulos)
assets/css/curso.css        Sistema de diseño completo
assets/js/curso.js          Navegación, progreso, quizzes, tareas y certificado
workflows/*.json            Workflows de n8n listos para importar
datos/*.csv, *.md           Datasets y documentos del caso Vereda
docs/brief.md               Brief interno de diseño y currícula (no es material del alumno)
docs/investigacion.md       Relevamiento de herramientas, precios y links (dic-2026)
```

Cada módulo incluye: objetivos, agenda de 90 minutos, conceptos con ejemplos, demo guiada, bloque “En Vereda”, adaptación “Para tu negocio”, tarea con checklist, solución paso a paso, errores comunes, quiz de 5 preguntas y recursos.

---

## 3. Modalidad semanal y desbloqueo

El curso está pensado para dictarse **una clase presencial por semana**:

- La primera semana es la **Semana 0**: quick wins con ChatGPT para nivelar al grupo.
- Después, cada clase abre un módulo y se hace la demo en vivo.
- El módulo queda abierto para practicar durante la semana.
- La semana siguiente se habilita el próximo, y los anteriores siguen disponibles.
- La tarea se entrega antes de la clase siguiente; el proyecto final cierra las semanas 12 y 13.

### Activar el modo cohorte

El sitio puede desbloquear un módulo cada 7 días automáticamente. Se configura al principio de `assets/js/curso.js`:

```js
const COHORTE = {
  activo: true,
  inicio: "2027-03-02T19:00:00-03:00", // fecha y hora de la Semana 0
  intervaloDias: 7,
  incluirSemanaCero: true
};
```

- `inicio` lleva la fecha de la **Semana 0** con offset horario.
- El módulo 1 se abre a los 7 días; el 2 a los 14; y así. Si no usás Semana 0, poné `incluirSemanaCero: false`.
- Para revisar un módulo antes de la clase, agregá `?preview=1` a la URL (por ejemplo `.../modulos/08-orquestacion.html?preview=1`).
- Los módulos bloqueados muestran la fecha de habilitación y no permiten avanzar con el quiz.

> Es un desbloqueo **pedagógico**, no una medida de seguridad: el HTML de todos los módulos está en el repositorio. Si necesitás bloqueo real, publicá cada módulo recién en su semana.

### Semana 0 obligatoria

Antes del módulo 1, `quick-wins.html` propone tres ejercicios con ChatGPT (contexto, bandeja y propuesta) para que el grupo pierda el miedo, mida el ahorro y entienda por qué un asistente no es una automatización. Es la primera clase del cronograma, de 60–90 minutos.

---

## 4. Publicación en GitHub Pages

El repositorio es **[github.com/MetalabSA/curso_Automatizaciones](https://github.com/MetalabSA/curso_Automatizaciones)**. Incluye un workflow de GitHub Actions (`.github/workflows/pages.yml`) que publica el sitio en cada push a `main`.

### Primera publicación

1. Entrá al repo → **Settings → Pages**.
2. En **Build and deployment → Source**, elegí **GitHub Actions**.
3. Hacé un push a `main` (o ejecutá **Actions → Publicar curso en GitHub Pages → Run workflow**).
4. Esperá 1–3 minutos. La URL queda así: `https://metalabsa.github.io/curso_Automatizaciones/`.

> El workflow copia solo el sitio a `_site` y agrega `.nojekyll`. No publica `docs/`, `tools/`, el ZIP ni el README interno.

> **Si el workflow falla con “Resource not accessible by integration”**, es porque GitHub Pages todavía no está habilitado. Andá a **Settings → Pages → Source: GitHub Actions**, guardá, y volvé a ejecutar el workflow desde **Actions → Publicar curso en GitHub Pages → Re-run all jobs**. Ese permiso solo se puede dar desde la interfaz de GitHub, no desde el repositorio.

### Actualizar el curso

```bash
git add .
git commit -m "Actualizar módulo X"
git push
```

GitHub Actions vuelve a desplegar solo. Si el workflow falla por permisos, revisá **Settings → Actions → General → Workflow permissions** y que Pages esté en “GitHub Actions”.

### Opción manual (sin Actions)

Si preferís no usar Actions: **Settings → Pages → Deploy from a branch**, branch `main`, carpeta `/ (root)`. El sitio funciona igual; solo perdés el deploy automático.

### Dominio propio (opcional)

En **Settings → Pages → Custom domain** poné tu dominio (por ejemplo `curso.tudominio.com`) y creá en tu proveedor de DNS un registro `CNAME` apuntando a `metalabsa.github.io`. Activá **Enforce HTTPS**.

### Límites de GitHub Pages

- 1 GB de sitio y 100 GB de tráfico por mes (límites blandos).
- Solo repositorios públicos en el plan gratuito. Si querés el material privado, usá Netlify/Cloudflare Pages o GitHub Pro.
- Si el curso se vuelve popular y superás el tráfico, movelo a Cloudflare Pages (banda ilimitada en el plan gratuito).

### Alternativas sin GitHub

- **Cloudflare Pages:** arrastrás la carpeta, dominio gratis, banda ilimitada.
- **Netlify Drop:** arrastrás la carpeta y ya tenés URL.
- **Vercel:** similar, ideal si después sumás backend.

---

## 5. Importar los workflows en n8n

1. En n8n: **Workflows → Create workflow → ⋯ → Import from file** (o arrastrá el `.json` al lienzo).
2. Abrí cada nodo con credencial vacía y conectá tu cuenta (Google, OpenAI, Telegram, etc.).
3. Reemplazá los placeholders: `PEGA_AQUI_EL_ID_DE_TU_PLANILLA`, `tu@email.com`, IDs de carpetas.
4. Ejecutá con **Execute workflow** y datos ficticios antes de activar.
5. Activá el workflow solo cuando las tres corridas de prueba hayan salido bien.

Los archivos usan nodos estándar de n8n 3.x. Si n8n pide “actualizar” un nodo al importar, aceptá: es normal entre versiones menores. Las credenciales nunca se incluyen en los JSON.

---

## 6. Cómo actualizar el contenido

- **Textos de un módulo:** editá el HTML correspondiente en `modulos/`. No hace falta tocar el CSS ni el JS.
- **Nuevo módulo o cambio de orden:** actualizá el array `MODULOS` al principio de `assets/js/curso.js` y el `data-module` del archivo.
- **Colores y tipografía:** variables al inicio de `assets/css/curso.css` (`:root`).
- **Nombre del curso / marca:** header y footer se generan en `assets/js/curso.js` (`renderHeader`, `renderFooter`).
- **Tu nombre como instructor:** agrégalo en `instructor.html` y en la portada si querés una sección de presentación.
- **Fechas de cohorte:** el sitio es atemporal; las fechas concretas conviene publicarlas en el grupo o en un aviso arriba de la portada.
- **Precios y versiones:** están centralizados en `recursos.html` y en los módulos 1–10. Revisalos antes de cada cohorte (ver `docs/investigacion.md`).

### Reiniciar el progreso

En `certificado.html` hay un botón **“Reiniciar mi progreso”**. También podés borrar la clave `curso-automatiza-v1` desde las herramientas de desarrollo del navegador (`Application → Local Storage`).

---

## 7. Estado del material (diciembre 2026)

- **n8n:** 3.5.x estable. Self-hosted requiere Docker (ya no se instala con `npm`). Cloud tiene prueba de 14 días con 1.000 ejecuciones y sin tarjeta.
- **Modelos:** los nombres y precios cambian mes a mes. El curso enseña a elegir por costo/capacidad, no a memorizar modelos. Los valores citados son referencia a diciembre de 2026.
- **Verificá antes de dictar:** precios de n8n, OpenAI, Anthropic y Gemini; límites de los planes gratuitos; y la UI exacta de n8n (los nodos de IA se actualizan seguido).

---

## 8. Privacidad y datos

- El sitio no tiene backend, cuentas, cookies ni analytics.
- El progreso y el nombre del certificado quedan solo en el navegador del alumno.
- Los workflows y datasets usan datos ficticios. No cargues datos reales de clientes en las prácticas.
- El certificado es una constancia de finalización del curso, no una certificación oficial.

---

## 9. Licencia y créditos

Material educativo de uso libre para dictar, adaptar y mejorar. Podés usarlo en tu curso, cobrarlo o modificar los ejemplos; se agradece mantener la referencia al curso original.

- Caso Vereda Café: ficticio, creado para este curso.
- n8n, OpenAI, Anthropic, Google, Telegram y el resto de marcas pertenecen a sus dueños.
- Tipografías: Fraunces e Inter (Google Fonts, licencia SIL Open Font).
- El sitio funciona sin dependencias de JavaScript de terceros.

---

## 10. Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| No aparece el header ni el sidebar | JavaScript bloqueado o archivo abierto sin la carpeta `assets/` | Servir por HTTP y verificar que `assets/js/curso.js` exista |
| El progreso no se guarda | Modo privado, `file://` restrictivo o storage lleno | Usar el sitio publicado o un servidor local |
| El quiz no habilita el botón de cierre | Falta responder correctamente alguna pregunta | Revisar el contador “X de 5 correctas” |
| El certificado dice “Todavía falta camino” | No están los 10 módulos cerrados | Completar quizzes y botón “Marcar módulo como completado” |
| Un workflow importado pide credenciales | Es lo esperado: los JSON no incluyen secretos | Conectar cada cuenta en n8n |
| Se ve distinto en otro navegador | Fuentes de Google bloqueadas | El sitio cae a Georgia/system-ui; sigue siendo usable |

---

## 11. Para dictar el curso

Abrí [`instructor.html`](instructor.html): tiene el plan minuto a minuto de los 11 encuentros, guion de demos, preguntas incómodas, logística técnica, mails listos y checklist por clase. La rúbrica del proyecto final está en [`proyecto.html`](proyecto.html).

### Bonus IA Partner (opcional)

El bonus [`modulos/11-ia-partner.html`](modulos/11-ia-partner.html) y el anexo [`anexo-ia-partner.html`](anexo-ia-partner.html) están inspirados en ideas del video [“Curso Definitivo de IA Partner en 8 horas”](https://www.youtube.com/watch?v=BMbg9SvJuc8) de Agustín Medina. No forman parte del certificado de 10 módulos y no reemplazan el camino de n8n: son una extensión para quien quiera vender implementaciones o trabajar con Claude Code. Los textos, ejemplos y adaptaciones son propios.

### Materiales descargables

- [`slides/`](slides/) — 11 presentaciones editables, una por encuentro, con notas del orador.
- [`descargas/slides-curso.zip`](descargas/slides-curso.zip) — las 11 presentaciones en un solo archivo.
- [`descargas/cuaderno-ejercicios.pdf`](descargas/cuaderno-ejercicios.pdf) — cuaderno de 32 páginas para imprimir y usar en clase.
- [`descargas/cuaderno-ejercicios.html`](descargas/cuaderno-ejercicios.html) — fuente del cuaderno, por si querés editar textos y regenerarlo.
