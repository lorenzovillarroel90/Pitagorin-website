"""Printable teaching notes, separate from worksheets and answer sheets."""
from reportlab.pdfbase import pdfmetrics

from dibujo import Book, INK, SOFT
from model import LEVELS, TOPICS
from catalog import CATALOG


def lines(text):
    line = ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if pdfmetrics.stringWidth(trial, "600", 13.5) > 475:
            yield line
            line = word
        else:
            line = trial
    yield line


def guide(path):
    book = Book(path, "Guía para docentes y familias", False)
    items = [(topic, item) for topic, group in CATALOG.items() for item in group]
    sections = [items[i:i+6] for i in range(0,len(items),6)]
    for page, section in enumerate(sections, 1):
        book.page = page-1
        book.topic = "Primaria"
        book.count = len(sections)
        book.dark, book.pale, book.bright, book.animal = (
            "#1B54B8", "#EAF4FF", "#589EFA", ["Fox","Dragon","Panda"][(page-1)%3])
        book.item = None
        book.start("Cómo acompañar cada ficha", "Si hace falta, tapa los pasos siguientes con una hoja.", "Guía para adultos")
        for i, (topic, lesson) in enumerate(section):
            y = 134 + i*107
            if i % 2 == 0:
                book.panel(y, 101)
            book.text(55, y+20, f"{TOPICS[topic][0]}   /   {LEVELS[lesson.level-1]}", 11.5, 900, book.dark)
            book.text(55, y+44, lesson.title, 17, 900, INK)
            tip = list(lines(lesson.tip))
            if len(tip) > 2:
                raise ValueError(lesson.slug)
            for j, text in enumerate(tip):
                book.text(55, y+67+19*j, text, 13.5, 600, SOFT)
        book.end()
    book.pdf.save()
