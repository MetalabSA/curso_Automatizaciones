#!/usr/bin/env python3
"""QA del sitio: enlaces locales, HTML balanceado, IDs duplicados y estructura de módulos."""
import re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
OPTIONAL = {"p","li","td","tr","th","option","dt","dd","thead","tbody","tfoot","colgroup","html","head","body"}

class Doc(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.links = []
        self.ids = []
        self.classes = []
        self.attrs = []
        self.quiz = []
        self.tasks = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.attrs.append((tag, a))
        if "id" in a: self.ids.append(a["id"])
        if "class" in a: self.classes.extend(a["class"].split())
        if "data-task" in a: self.tasks.append(a["data-task"])
        if "data-correct" in a: self.quiz.append(a.get("data-quiz"))
        for key in ("href", "src"):
            if key in a: self.links.append(a[key])
        if tag in VOID: return
        if tag in OPTIONAL:
            # cierre implícito de la misma etiqueta opcional
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    if self.stack[-1] not in OPTIONAL:
                        break
                    self.stack.pop()
                if self.stack and self.stack[-1] == tag:
                    self.stack.pop()
        self.stack.append(tag)
    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.append(a["id"])
        if "class" in a: self.classes.extend(a["class"].split())
        for key in ("href", "src"):
            if key in a: self.links.append(a[key])
    def handle_endtag(self, tag):
        if tag in VOID: return
        if tag in OPTIONAL and tag not in self.stack:
            return
        if not self.stack:
            self.errors.append(f"cierre </{tag}> sin apertura")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        else:
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    t = self.stack.pop()
                    if t not in OPTIONAL:
                        self.errors.append(f"</{tag}> cierra mal: quedó abierto <{t}>")
                if self.stack: self.stack.pop()
            else:
                self.errors.append(f"cierre </{tag}> sin apertura")

def check(path: Path):
    html = path.read_text(encoding="utf-8", errors="replace")
    d = Doc(); d.feed(html)
    problems = []
    left = [t for t in d.stack if t not in OPTIONAL]
    if left: problems.append("sin cerrar: " + ", ".join(left))
    problems += d.errors
    dup = sorted({x for x in d.ids if d.ids.count(x) > 1})
    if dup: problems.append("IDs duplicados: " + ", ".join(dup))
    missing = []
    for link in d.links:
        if not link or link.startswith(("http://","https://","mailto:","tel:","javascript:","data:","#")):
            continue
        clean = unquote(urlparse(link).path)
        if not clean: continue
        target = (path.parent / clean).resolve()
        if not target.exists():
            missing.append(link)
    if missing: problems.append("enlaces roto(s): " + ", ".join(sorted(set(missing))))
    if ("PEGA_AQUI" in html or "COMPLETAR" in html) and path.name not in ("recursos.html", "instructor.html"):
        problems.append("contiene placeholders PEGA_AQUI/COMPLETAR")
    voseo = re.findall(r"\b(vos|tenés|podés|querés|sabés|mostrá|hacé|empezá|elegí|probá|medí|citá|derivá|enseñá|guardá|escribí|explicá|conectá|dibujá|aprobá|pasá|dejá|copiá|ejecutá|completás|aceptás|elegís)\b", html, re.I)
    if voseo:
        problems.append("voseo: " + ", ".join(sorted(set(voseo))))
    rel = path.relative_to(ROOT)
    print(("OK   " if not problems else "FAIL ") + str(rel))
    for p in problems: print("     - " + p)
    return not problems, d

def module_check(path: Path, d: Doc, n: int):
    problems = []
    if f'data-module="{n}"' not in path.read_text(encoding="utf-8"):
        problems.append(f"falta data-module={n}")
    if len(d.quiz) != 5: problems.append(f"quiz: {len(d.quiz)} preguntas (esperadas 5)")
    if not d.tasks: problems.append("sin data-task en la tarea")
    if len(d.tasks) != len(set(d.tasks)): problems.append("data-task duplicados")
    html = path.read_text(encoding="utf-8")
    for needle in ('class="module-end"', 'id="modnav"', 'js-complete', 'data-complete-status'):
        if needle not in html: problems.append("falta " + needle)
    # cada pregunta tiene explicación y opción correcta existente
    for i, m in enumerate(re.finditer(r'<article class="quiz-q"([^>]*)>(.*?)</article>', html, re.S), 1):
        attrs, body = m.group(1), m.group(2)
        cm = re.search(r'data-correct="([a-d])"', attrs)
        if not cm: problems.append(f"pregunta {i} sin data-correct"); continue
        if f'data-opt="{cm.group(1)}"' not in body:
            problems.append(f"pregunta {i}: no existe la opción correcta {cm.group(1)}")
        if 'data-explain="' not in attrs: problems.append(f"pregunta {i} sin data-explain")
    if problems:
        print("     MÓDULO: " + "; ".join(problems))
    return not problems

def main():
    files = [ROOT/"index.html", ROOT/"empezar.html", ROOT/"quick-wins.html", ROOT/"google.html", ROOT/"telegram.html", ROOT/"anexo-n8n.html", ROOT/"anexo-ia-partner.html", ROOT/"copiar-pegar.html", ROOT/"proyecto.html", ROOT/"certificado.html"]
    files += sorted((ROOT/"modulos").glob("*.html"))
    files += [p for p in [ROOT/"recursos.html", ROOT/"instructor.html"] if p.exists()]
    ok = True
    for f in files:
        if not f.exists():
            print(f"MISSING {f.relative_to(ROOT)}"); ok = False; continue
        good, d = check(f)
        ok = ok and good
        if f.parent.name == "modulos":
            m = re.search(r"(\d+)-", f.name)
            if m and int(m.group(1)) <= 10:
                ok = module_check(f, d, int(m.group(1))) and ok
    print("\nRESULTADO:", "TODO OK" if ok else "HAY PROBLEMAS")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
