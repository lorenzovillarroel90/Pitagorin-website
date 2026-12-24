"""Generate individual lesson PDFs, per-topic books, and their cover images."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image
from catalog import metadata, CATALOG
from model import TOPICS
from dibujo import Book, ROOT
from templates import pages
from checks import EXPECTED, verify
from guide import guide

DEST = ROOT.parents[1] / "website/es/recursos"
REVIEW = os.environ.get("PITAGORIN_REVIEW")


def preview(filename):
    with TemporaryDirectory() as work:
        subprocess.run(["pdftoppm", "-scale-to", "1190", "-png", str(filename), work+"/page"], check=True)
        for i, file in enumerate(sorted(Path(work).glob("*.png"))):
            if REVIEW:
                target = Path(REVIEW) / "Paginas"
                target.mkdir(exist_ok=True, parents=True)
                (target / f"{filename.stem}-{i+1}.png").write_bytes(file.read_bytes())
            if i == 0 and filename.stem != "guia" and not filename.stem.endswith("-soluciones"):
                with Image.open(file) as im:
                    im.resize((680,962), Image.Resampling.LANCZOS).save(filename.with_suffix(".webp"),
                                                                       quality=86, method=6)


def make(topic, items, slug, title, *, bundle=False):
    keys = {}
    for solved in (False, True):
        suffix = "-soluciones" if solved else ""
        target = DEST / f"{slug}{suffix}.pdf"
        book = Book(target, title, solved)
        for lesson in items:
            examples, tasks = pages(lesson)
            sequence = tasks if solved else examples + tasks
            book.lesson(lesson, topic, len(sequence))
            for render in sequence:
                render(book)
            verify(lesson.slug, book.answers)
            if not solved:
                keys[lesson.slug] = book.answers
            elif keys[lesson.slug] != book.answers:
                raise ValueError(f"{lesson.slug} has inconsistent answer slots")
        book.pdf.save()
        if not bundle:
            preview(target)
    return keys


def build():
    DEST.mkdir(exist_ok=True, parents=True)
    data = metadata()
    slugs = [item["slug"] for item in data["items"]]
    if len(set(slugs)) != len(slugs) or set(slugs) != set(EXPECTED):
        raise ValueError("Check unique slugs and independent answer fixtures in checks.py")
    guide(DEST/"guia.pdf")
    preview(DEST/"guia.pdf")
    keys = {}
    for topic, items in CATALOG.items():
        for lesson in items:
            print(lesson.slug, flush=True)
            keys.update(make(topic, [lesson], lesson.slug, lesson.title))
        make(topic, items, "cuaderno-"+topic, TOPICS[topic][0], bundle=True)
    (DEST/"catalogo.json").write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n")
    if REVIEW:
        (Path(REVIEW)/"respuestas.json").write_text(json.dumps(keys, indent=2)+"\n")


if __name__ == "__main__":
    build()
