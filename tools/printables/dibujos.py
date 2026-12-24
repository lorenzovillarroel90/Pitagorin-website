"""Modelos para contar. El tamaño de cada grupo responde al número indicado."""
from dibujo import INK, SUN, WHITE


def stars(b, x, y, n, step=26, filled=None):
    for i in range(n):
        fill = SUN if filled is None or i < filled else WHITE
        b.star(x+i*step, y, step*.415, fill, INK, 1.3)


def group_ten(b, x, y, extra, filled, example=True):
    """Dos grupos de cinco a la izquierda y las unidades sueltas a la derecha."""
    if example or b.solved:
        b.box(x-19, y-18, 150, 66, 12, WHITE, b.dark, 2)
    stars(b, x, y, 5, 28, filled)
    stars(b, x, y+30, 5, 28, filled-5)
    stars(b, x+176, y+15, extra, 28, 0)


def plate(b, x, y, size=50):
    b.box(x-size/2, y-size/2, size, size, 1, "#DFD3FF", INK, 1.15)
    for i in range(1,10):
        offset = (i-5)*size/10
        b.line(x+offset, y-size/2, x+offset, y+size/2, "#655089", .55)
        b.line(x-size/2, y+offset, x+size/2, y+offset, "#655089", .55)


def rod(b, x, y, size=55):
    w = size/6
    b.box(x-w/2, y-size/2, w, size, .7, SUN, INK, 1.1)
    for i in range(1,10):
        b.line(x-w/2, y+(i-5)*size/10, x+w/2, y+(i-5)*size/10, INK, .74)


def cube(b, x, y, size=21):
    b.box(x-size/2, y-size/2, size, size, 3, "#77E5D2", INK, 1.25)


def cross(b, x, y, dx, dy):
    for sign in (-1,1):
        for weight, color in [(5,WHITE),(2.6,INK)]:
            b.line(x-dx, y-sign*dy, x+dx, y+sign*dy, color, weight)


def blocks(b, kind, n, x, y, remove=0, compact=False):
    """Tacha a la derecha, de modo que quede un conjunto continuo a la izquierda."""
    draw, step, size, dx, dy = {
        "centenas": (plate, 60, 46, 22, 22),
        "decenas": (rod, 32, 54, 9, 25),
        "unidades": (cube, 30, 21, 11, 11),
    }[kind]
    if compact:
        step, size, dx, dy = {
            "centenas": (45, 36, 18, 18),
            "decenas": (25, 45, 8, 21),
            "unidades": (23, 16, 8, 8),
        }[kind]
    for i in range(n):
        cx = x+(i-(n-1)/2)*step
        draw(b, cx, y, size)
        if i >= n-remove:
            cross(b, cx, y, dx, dy)
