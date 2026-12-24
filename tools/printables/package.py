"""Portable archive with local links. Only the PDFs and the printable index leave the website tree."""
import argparse
from html import escape
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

SOURCE = Path(__file__).resolve().parents[2] / "website/es/recursos"


def create(folder):
    folder.mkdir(exist_ok=True, parents=True)
    data = json.loads((SOURCE/"catalogo.json").read_text())
    output = ['''<!doctype html><html lang="es"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Fichas de matemáticas para Primaria · Pitagorin</title>
    <style>body{font:1rem/1.5 system-ui;color:#162447;max-width:56rem;margin:auto;padding:2rem 1rem}
    a{color:#2248b4;text-underline-offset:.2em}h2{margin-top:2rem;color:#5031a0}
    li{padding:.75rem 0;border-bottom:1px solid #bdc9df;break-inside:avoid}
    h2{break-after:avoid}p{margin:.25rem 0}.note{font-size:.92em;color:#3b5176}</style>
    <main><h1>Matemáticas paso a paso</h1>
    <p>Fichas para Primaria · Español · A4</p>
    <p>Elige una actividad o imprime el cuaderno de cada tema. Las soluciones se consultan aparte.
    En las fichas guiadas puedes tapar los pasos siguientes con una hoja.</p>
    <p><a href="guia.pdf">Guía para docentes y familias</a></p>''']
    files = ["guia.pdf"]
    for key, name in data["topics"].items():
        items = [i for i in data["items"] if i["topic"] == key]
        first, second = f"cuaderno-{key}.pdf", f"cuaderno-{key}-soluciones.pdf"
        files.extend([first,second])
        output.append(f'''<section><h2>{name}</h2><p><a href="{first}">Cuaderno de {name.lower()}</a>
          · <a href="{second}">Soluciones del cuaderno</a></p><ol>''')
        for item in items:
            first, second = item["files"]["sheet"], item["files"]["answers"]
            files.extend([first,second])
            output.append(f'''<li><strong><a href="{first}">{escape(item["title"])}</a></strong>
             · <a href="{second}">Soluciones</a>
             <p class="note">{item["level"]} · {item["sheets"]} páginas</p>
             <p>{escape(item["goal"])}</p></li>''')
        output.append("</ol></section>")
    index = "\n".join(output)+"</main></html>\n"
    with ZipFile(folder/"Pitagorin-Primaria.zip", "w", ZIP_DEFLATED) as archive:
        archive.writestr("Pitagorin-Primaria/Indice.html", index)
        for file in files:
            archive.write(SOURCE/file, "Pitagorin-Primaria/"+file)
    root = SOURCE.as_uri()
    (folder/"Indice.html").write_text(index.replace('href="', f'href="{root}/'), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    create(parser.parse_args().folder.resolve())
