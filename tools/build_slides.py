# -*- coding: utf-8 -*-
"""Genera las 11 presentaciones del curso a partir de slides_content.py."""
import os, sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

sys.path.insert(0, str(Path(__file__).parent))
from slides_content import DECKS

OUT = Path(__file__).resolve().parent.parent / "slides"
OUT.mkdir(exist_ok=True)

BG = RGBColor(0xFB, 0xF7, 0xF0)
INK = RGBColor(0x24, 0x1A, 0x12)
MUTED = RGBColor(0x6B, 0x5A, 0x4B)
TERRA = RGBColor(0xB6, 0x52, 0x2E)
TERRA_DARK = RGBColor(0x8E, 0x3D, 0x20)
SAGE = RGBColor(0x5C, 0x7A, 0x58)
GOLD = RGBColor(0xD8, 0xA2, 0x4A)
LINE = RGBColor(0xE8, 0xDD, 0xCE)
CARD = RGBColor(0xF4, 0xEC, 0xDF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PALE = RGBColor(0xEF, 0xE3, 0xD2)

TITLE_FONT = "Georgia"
BODY_FONT = "Arial"
W, H = Inches(13.333), Inches(7.5)


def rgb(hexstr):
    return RGBColor.from_string(hexstr)


def add_rect(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(1)
    shp.shadow.inherit = False
    return shp


def add_text(slide, x, y, w, h, text="", size=16, color=INK, bold=False,
             font=BODY_FONT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
             spacing=1.0, italic=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = spacing
    run = p.add_run()
    run.text = text
    f = run.font
    f.name = font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    return box


def add_rich(slide, x, y, w, h, parts, size=16, font=BODY_FONT, align=PP_ALIGN.LEFT,
             spacing=1.0, anchor=MSO_ANCHOR.TOP):
    """parts: list of (text, color, bold) runs in one paragraph."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = spacing
    for text, color, bold in parts:
        r = p.add_run()
        r.text = text
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
    return box


def add_bullets(slide, x, y, w, h, bullets, size=17, color=INK, accent=TERRA, spacing=12):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for i, text in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.12
        p.space_after = Pt(spacing)
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(Emu(Inches(0.32))))
        pPr.set("indent", str(-Emu(Inches(0.32))))
        r1 = p.add_run()
        r1.text = "•  "
        r1.font.name = BODY_FONT
        r1.font.size = Pt(size)
        r1.font.bold = True
        r1.font.color.rgb = accent
        r2 = p.add_run()
        r2.text = text
        r2.font.name = BODY_FONT
        r2.font.size = Pt(size)
        r2.font.color.rgb = color
    return box


def header(slide, deck, slide_no, total):
    # barra lateral
    add_rect(slide, 0, 0, 0.09, 7.5, TERRA)
    add_text(slide, 0.65, 0.35, 7.5, 0.25, "CURSO AUTOMATIZA · LEONARDO ESPERON", 9, MUTED, True)
    # línea y pie
    add_rect(slide, 0.65, 7.02, 12.03, 0.012, LINE)
    label = f"{deck['week']} · {deck['title']}"
    add_text(slide, 0.65, 7.12, 9.5, 0.22, label, 8.5, MUTED)
    add_text(slide, 11.0, 7.12, 1.7, 0.22, f"{slide_no:02d} / {total:02d}", 8.5, MUTED, align=PP_ALIGN.RIGHT)


def slide_title(slide, kicker, title, title_size=30):
    if kicker:
        add_text(slide, 0.65, 0.95, 11.8, 0.28, kicker.upper(), 10.5, TERRA, True)
    add_text(slide, 0.65, 1.25, 12.0, 0.95, title, title_size, INK, True, TITLE_FONT, spacing=0.98)
    add_rect(slide, 0.67, 2.22, 0.85, 0.045, TERRA)


def cover(prs, deck):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    add_rect(s, 0, 0, 0.14, 7.5, TERRA)
    add_text(s, 0.7, 0.45, 8.0, 0.3, "AUTOMATIZA · CURSO DE AUTOMATIZACIÓN E IA", 9.5, MUTED, True)
    add_text(s, 0.7, 1.55, 8.4, 0.4, deck["week"].upper(), 12, TERRA, True)
    # número grande
    add_text(s, 9.0, 0.75, 3.9, 3.2, str(deck["n"]).zfill(2), 180, PALE, True, TITLE_FONT, PP_ALIGN.RIGHT)
    add_rect(s, 0.72, 2.12, 1.15, 0.06, TERRA)
    tsize = 46 if len(deck["title"]) <= 24 else 40
    add_text(s, 0.7, 2.38, 8.5, 1.85, deck["title"], tsize, INK, True, TITLE_FONT, spacing=0.95)
    add_text(s, 0.72, 4.35, 7.6, 0.95, deck["subtitle"], 18, MUTED, False, BODY_FONT, spacing=1.15)
    # chips
    chips = ["90 minutos", "Presencial", "Práctica"]
    x = 0.72
    for c in chips:
        add_rect(s, x, 5.55, 1.55, 0.36, CARD, LINE, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, x + 0.12, 5.62, 1.35, 0.22, c, 9.5, MUTED, True, BODY_FONT, PP_ALIGN.CENTER)
        x += 1.7
    add_text(s, 0.72, 6.55, 8.0, 0.3, "Leonardo Esperon · Curso Automatiza", 11, INK, True)
    add_text(s, 9.0, 6.5, 3.7, 0.3, "de 0 a 100 con IA", 11, MUTED, False, BODY_FONT, PP_ALIGN.RIGHT)
    set_notes(s, f"Presenta el objetivo de {deck['week']}. Conecta con lo que vieron la semana anterior y con la tarea.")


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def summary_slide(prs, deck, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "En 3 minutos", "Lo que tienes que llevarte")
    add_bullets(s, 0.7, 2.55, 7.2, 4.0, deck["summary"], 17, INK, TERRA, 14)
    ct, cc = deck["summary_card"]
    add_rect(s, 8.35, 2.45, 4.25, 2.7, CARD, None, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, 8.65, 2.7, 3.7, 0.3, ct.upper(), 10, TERRA_DARK, True)
    add_text(s, 8.65, 3.1, 3.65, 1.8, cc, 15, INK, False, BODY_FONT, spacing=1.15)
    set_notes(s, "Lee solo los titulares. El detalle está en el módulo; la clase es para entender y practicar.")


def agenda_slide(prs, deck, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "Agenda", "Los 90 minutos")
    y = 2.42
    for t, title, desc in deck["agenda"]:
        add_rect(s, 0.7, y, 0.82, 0.42, TERRA, None, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, 0.7, y + 0.09, 0.82, 0.24, t, 10.5, WHITE, True, BODY_FONT, PP_ALIGN.CENTER)
        add_text(s, 1.72, y - 0.02, 3.0, 0.3, title, 14.5, INK, True)
        add_text(s, 4.55, y - 0.01, 7.9, 0.3, desc, 12, MUTED)
        y += 0.82
    set_notes(s, "Marca los tiempos y avisa cuándo se hace la pausa. Si el grupo se traba, recortá la demo, no el taller.")


def concept_slide(prs, deck, concept, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, concept["kicker"], concept["title"])
    add_bullets(s, 0.7, 2.55, 7.1, 4.0, concept["bullets"], 16.5, INK, TERRA, 12)
    if concept.get("card"):
        ct, cc = concept["card"]
        add_rect(s, 8.2, 2.5, 4.4, 2.75, CARD, None, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, 8.5, 2.75, 3.8, 0.28, ct.upper(), 10, TERRA_DARK, True)
        add_text(s, 8.5, 3.12, 3.75, 1.9, cc, 13.5, INK, False, BODY_FONT, spacing=1.18)
    set_notes(s, concept.get("note", "Explica el concepto con un ejemplo y después pasa a la práctica."))


def flow_slide(prs, deck, visual, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "El diagrama", visual["title"])
    nodes = visual["nodes"]
    n = len(nodes)
    gap = 0.55
    bw = (11.9 - gap * (n - 1)) / n
    y = 3.05
    for i, (title, sub) in enumerate(nodes):
        x = 0.7 + i * (bw + gap)
        fill = CARD if i < n - 1 else RGBColor(0xE8, 0xEF, 0xE4)
        add_rect(s, x, y, bw, 1.35, fill, LINE, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, x + 0.12, y + 0.28, bw - 0.24, 0.5, title, 13, INK, True, BODY_FONT, PP_ALIGN.CENTER)
        add_text(s, x + 0.12, y + 0.82, bw - 0.24, 0.3, sub, 9.5, MUTED, False, BODY_FONT, PP_ALIGN.CENTER)
        if i < n - 1:
            ax = x + bw + 0.12
            add_rect(s, ax, y + 0.53, 0.3, 0.28, TERRA, None, MSO_SHAPE.RIGHT_ARROW)
    add_text(s, 0.7, 5.1, 11.9, 0.6, visual["caption"], 14, MUTED, False, BODY_FONT, PP_ALIGN.CENTER, spacing=1.2)
    add_rect(s, 5.9, 5.0, 1.5, 0.03, GOLD)
    set_notes(s, "Dibuja el flujo en el pizarrón mientras lo explicas. El diagrama es una ayuda, no la clase.")


def compare_slide(prs, deck, visual, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "Comparación", visual["title"])
    for i, (title, items) in enumerate([visual["left"], visual["right"]]):
        x = 0.7 + i * 6.15
        fill = RGBColor(0xFD, 0xF4, 0xF2) if i == 0 else RGBColor(0xE8, 0xEF, 0xE4)
        add_rect(s, x, 2.45, 5.75, 3.55, fill, LINE, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, x + 0.3, 2.7, 5.1, 0.35, title, 16, TERRA_DARK if i == 0 else SAGE, True)
        add_bullets(s, x + 0.3, 3.2, 5.1, 2.6, items, 13.5, INK, TERRA if i == 0 else SAGE, 8)
    add_text(s, 0.7, 6.25, 11.9, 0.4, visual.get("caption", ""), 13, MUTED, False, BODY_FONT, PP_ALIGN.CENTER)
    set_notes(s, "No leas las dos columnas: haz que el grupo adivine las diferencias antes de mostrarlas.")


def demo_slide(prs, deck, demo, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "Demo en vivo", demo["title"])
    y = 2.5
    for i, step in enumerate(demo["steps"], 1):
        add_text(s, 0.72, y, 0.55, 0.35, f"{i:02d}", 12, TERRA, True, TITLE_FONT)
        add_text(s, 1.35, y - 0.02, 7.3, 0.45, step, 14.5, INK, False, BODY_FONT, spacing=1.05)
        y += 0.72
    add_rect(s, 9.2, 2.45, 3.35, 3.7, INK, None, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, 9.5, 2.7, 2.75, 0.3, "EN CLASE", 9.5, GOLD, True)
    add_text(s, 9.5, 3.1, 2.75, 2.6, demo.get("note", "Construye en vivo y muestra un error."), 12.5, WHITE, False, BODY_FONT, spacing=1.2)
    set_notes(s, demo.get("note", "Haz la demo en vivo. Si algo falla, muestra cómo lo diagnosticas."))


def task_slide(prs, deck, task, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "Tarea de la semana", task["title"])
    y = 2.5
    for i, step in enumerate(task["steps"], 1):
        add_rect(s, 0.7, y, 0.34, 0.34, TERRA, None, MSO_SHAPE.OVAL)
        add_text(s, 0.7, y + 0.05, 0.34, 0.22, str(i), 10, WHITE, True, BODY_FONT, PP_ALIGN.CENTER)
        add_text(s, 1.25, y - 0.02, 7.5, 0.45, step, 14, INK, False, BODY_FONT)
        y += 0.75
    add_rect(s, 9.2, 2.45, 3.4, 3.1, CARD, None, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, 9.5, 2.7, 2.8, 0.28, "ENTREGABLE", 9.5, TERRA_DARK, True)
    add_text(s, 9.5, 3.08, 2.8, 2.1, task["deliverable"], 13, INK, False, BODY_FONT, spacing=1.2)
    add_text(s, 0.7, 6.25, 11.9, 0.3, "Se entrega antes de la próxima clase. Sin excepciones: la práctica es la mitad del curso.", 10, MUTED, False, BODY_FONT)
    set_notes(s, "Arranca la tarea en clase. Los últimos cinco minutos son para dudas y para que se lleven el primer paso hecho.")


def errors_slide(prs, deck, errors, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, BG)
    header(s, deck, no, total)
    slide_title(s, "Ojo con esto", "Errores comunes")
    positions = [(0.7, 2.5), (6.8, 2.5), (0.7, 4.35), (6.8, 4.35)]
    for (x, y), text in zip(positions, errors):
        add_rect(s, x, y, 5.75, 1.55, WHITE, LINE, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(s, x + 0.25, y + 0.28, 0.4, 0.4, "✕", 18, TERRA, True)
        add_text(s, x + 0.75, y + 0.25, 4.7, 1.0, text, 13.5, INK, False, BODY_FONT, spacing=1.1)
    set_notes(s, "Preguntá si alguien reconoce alguno. El error compartido se recuerda más que la regla.")


def closing_slide(prs, deck, no, total):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(s, 0, 0, 13.333, 7.5, INK)
    add_rect(s, 0, 0, 0.14, 7.5, TERRA)
    add_text(s, 0.8, 0.6, 8.0, 0.3, "CURSO AUTOMATIZA · LEONARDO ESPERON", 9, RGBColor(0xB9, 0xA8, 0x93), True)
    add_text(s, 0.8, 2.0, 11.4, 1.6, deck["closing"]["title"], 44, WHITE, True, TITLE_FONT, spacing=0.98)
    add_rect(s, 0.82, 3.65, 1.1, 0.05, GOLD)
    add_text(s, 0.8, 3.95, 10.6, 1.2, deck["closing"]["text"], 18, RGBColor(0xD9, 0xCB, 0xB8), False, BODY_FONT, spacing=1.25)
    add_text(s, 0.8, 6.05, 10.8, 0.45, "PRÓXIMO ENCUENTRO", 9.5, GOLD, True)
    add_text(s, 0.8, 6.38, 10.8, 0.5, deck["closing"]["next"], 17, WHITE, True)
    set_notes(s, "Cierra con la tarea y la próxima fecha. No agregues contenido nuevo en los últimos dos minutos.")


def build(deck):
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    total = 10
    cover(prs, deck)
    summary_slide(prs, deck, 2, total)
    agenda_slide(prs, deck, 3, total)
    concept_slide(prs, deck, deck["concepts"][0], 4, total)
    concept_slide(prs, deck, deck["concepts"][1], 5, total)
    if deck["visual"]["type"] == "flow":
        flow_slide(prs, deck, deck["visual"], 6, total)
    else:
        compare_slide(prs, deck, deck["visual"], 6, total)
    demo_slide(prs, deck, deck["demo"], 7, total)
    task_slide(prs, deck, deck["task"], 8, total)
    errors_slide(prs, deck, deck["errors"], 9, total)
    closing_slide(prs, deck, 10, total)
    path = OUT / f"{deck['slug']}.pptx"
    prs.save(path)
    return path


if __name__ == "__main__":
    for d in DECKS:
        p = build(d)
        print("OK", p.name)
