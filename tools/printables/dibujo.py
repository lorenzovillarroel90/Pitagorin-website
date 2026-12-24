"""Primitivas para las páginas A4, con coordenadas internas en puntos."""
from model import TOPICS, LEVELS
from checks import verify_equation
from pathlib import Path
from math import cos, sin, pi

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent
RES = ROOT / "Recursos"
W, H = A4
INK, SOFT, RULE = "#152949", "#394E6A", "#687F99"
WHITE, SUN, WARM = "#FFFFFF", "#FFCA3A", "#FFF0B0"
COLORS = [
    ("#1B54B8", "#EAF4FF", "#589EFA", "Fox", "Sumas con llevadas"),
    ("#6734AB", "#F2EEFF", "#AD91F6", "Dragon", "Restas con ceros"),
    ("#00695F", "#E5F8F3", "#2CC6A8", "Panda", "Tablas de multiplicar"),
]
FONTS = {600: "Nunito SemiBold", 800: "Nunito ExtraBold", 900: "Nunito Black"}
for weight in FONTS:
    pdfmetrics.registerFont(TTFont(str(weight), str(RES / f"Nunito-{weight}.ttf")))


class Book:
    def __init__(self, path, title, solved):
        self.solved = solved
        self.name = "Soluciones" if solved else "Alumnado"
        self.pdf = Canvas(str(path), pagesize=A4, initialFontName="600", lang="es-ES", invariant=1)
        self.pdf.setAuthor("Pitagorin")
        self.pdf.setTitle(f"{title} | {self.name} | Pitagorin")

    def lesson(self, item, topic, count):
        self.item, self.count = item, count
        self.topic, theme = TOPICS[topic]
        self.dark, self.pale, self.bright, self.animal, _ = COLORS[theme-1]
        self.page = 0
        self.answers = []

    def start(self, title, intro, mode):
        self.page += 1
        self.pdf.setLineCap(1)
        self.pdf.setLineJoin(1)
        self.star(44, 44, 9.5, SUN, INK, 1.15)
        label = "Soluciones" if self.solved else mode
        self.text(61, 48, f"{self.topic}   /   {label}".upper(), 11.6, 900, self.dark)
        self.fit(35, 83, title, 29, 900, INK, 415)
        self.fit(36, 110, intro, 14, 600, SOFT, 421)
        self.mascot(self.animal)
        self.line(36, 783, 559, 783, "#B2C4D8", .95)
        self.box(36, 794, 18, 18, 5, INK)
        self.text(45, 807.7, "π", 16, 900, SUN, "middle")
        self.text(61, 807, "Pitagorin", 11.6, 900)
        self.fit(124, 807, self.item.title if self.item else "Guía para docentes y familias", 10.5, 800, SOFT, 245)
        level = LEVELS[self.item.level-1] if self.item else "Primaria"
        self.text(559, 807, f"{level}    /    {self.page} de {self.count}",
                  10.5, 800, SOFT, "end")

    def end(self):
        self.pdf.showPage()

    def fit(self, x, y, value, size, wt, color, width, anchor="start"):
        size = min(size, size*width / pdfmetrics.stringWidth(value, str(wt), size))
        if size < 12.4 and y < 780:
            raise ValueError(f"{self.item.slug} {value} too long ({size:.1f} pt)")
        self.text(x, y, value, size, wt, color, anchor)

    def mascot(self, animal):
        path = ROOT.parents[1] / "website/assets/recursos" / f"Adventure{animal}.png"
        self.star(462, 56, 6, self.bright)
        self.star(553, 98, 6, SUN)
        self.star(544, 36, 4.5, self.dark)
        x, y, d = 463, 24, 93
        self.pdf.drawImage(str(path), x, H-y-d, d, d, mask="auto")

    def text(self, x, y, value, size=13, wt=600, color=INK, anchor="start"):
        value = str(value)
        font = str(wt)
        w = pdfmetrics.stringWidth(value, font, size)
        left = x - {"start": 0, "middle": w/2, "end": w}[anchor]
        self.pdf.setFillColor(HexColor(color))
        self.pdf.setFont(font, size)
        self.pdf.drawString(left, H-y, value)
        if left < 28 or left+w > W-28:
            raise ValueError(f"{self.item.slug}: {value!r} outside print area at {left:.1f}..{left+w:.1f}")
        return w

    def mid(self, x, y, *args):
        return self.text(x, y, *args, anchor="middle")

    def style(self, fill, stroke, weight):
        if fill:
            self.pdf.setFillColor(HexColor(fill))
        if stroke:
            self.pdf.setStrokeColor(HexColor(stroke))
            self.pdf.setLineWidth(weight)

    def box(self, x, y, w, h, r=0, fill=None, stroke=None, weight=1):
        self.style(fill, stroke, weight)
        self.pdf.roundRect(x, H-y-h, w, h, r, stroke=int(bool(stroke)), fill=int(bool(fill)))

    def line(self, x, y, x2, y2, color=RULE, weight=1, dash=None):
        self.style(None, color, weight)
        if dash:
            self.pdf.setDash(dash)
        self.pdf.line(x, H-y, x2, H-y2)
        self.pdf.setDash()

    def star(self, x, y, r, fill=SUN, stroke=None, weight=1):
        self.style(fill, stroke, weight)
        path = self.pdf.beginPath()
        for i in range(10):
            a = pi*i/5
            radius = r if i % 2 == 0 else .52*r
            px, py = x+radius*sin(a), y-radius*cos(a)
            (path.lineTo if i else path.moveTo)(px, H-py)
        path.close()
        self.pdf.drawPath(path, stroke=int(bool(stroke)), fill=int(bool(fill)))

    def arrow(self, x, y, x2, color=None):
        for a,b in [(x, y), (x2-5, y-4), (x2-5, y+4)]:
            self.line(a, b, x2, y, color or self.dark, 1.7)

    def step(self, n, y, title, detail=None):
        self.box(36, y-20, 28, 28, 9, self.dark)
        self.mid(50, y+1, n, 16, 900, WHITE)
        self.fit(76, y, title, 18.5, 900, INK, 477)
        if detail:
            self.fit(76, y+25, detail, 14.5, 600, SOFT, 477)

    def panel(self, y, h):
        self.box(36, y, 523, h, 16, self.pale)

    def result(self, y, value, note=None):
        h = 84 if note else 60
        self.box(36, y, 523, h, 16, self.pale)
        self.mid(297.5, y+38, value, 24, 900, self.dark)
        if note:
            self.mid(297.5, y+65, note, 14.5, 800)

    def answer(self, x, y, value, w=75, h=42, size=22):
        """Un recuadro de respuesta por pregunta. El punto de anclaje es el centro."""
        self.answers.append(value)
        self.box(x-w/2, y-h/2, w, h, 8, WHITE, INK, 1.45)
        if self.solved:
            self.mid(x, y+size*.35, value, size, 900, self.dark)

    def equation(self, x, y, label, value, unit="", width=73, size=20):
        verify_equation(label, value)
        w = self.text(x, y+size*.35, label, size, 800)
        x += w+13
        self.answer(x+width/2, y, value, width)
        if unit:
            self.text(x+width+12, y+6, unit, 16, 800)

    def solo(self, y, title):
        self.line(36, y-23, 559, y-23, "#A2B6CA", 1.1)
        self.box(36, y-5, 123, 27, 9, WARM)
        self.mid(97.5, y+13, "AHORA TÚ", 13, 900)
        self.text(173, y+15, title, 19, 900)

    def work(self, y, height, lines):
        self.box(36, y, 523, height, 12, self.pale)
        for i, line in enumerate(lines):
            pos = y+(i+1)*height/(len(lines)+.15)-10
            self.line(56, pos, 539, pos, RULE, .8, [2,3])
            if self.solved:
                self.text(62, pos-7, line, 16, 800, self.dark)
