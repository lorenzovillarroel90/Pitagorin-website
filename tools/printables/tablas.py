"""De las filas a la suma repetida y la multiplicación."""
from dibujo import SOFT, WHITE
from dibujos import stars


def example(b):
    b.start("¿Cuántas estrellas hay?", "Una fila es un grupo de estrellas colocadas en línea.", "Ejemplo")
    b.step(1, 161, "Cuento las estrellas de cada fila.")
    b.panel(189, 215)
    for i in range(3):
        y = 232 + i*65
        b.text(67, y+6, f"Fila {i+1}", 16.5, 900, b.dark)
        b.box(151, y-24, 197, 48, 14, WHITE)
        stars(b, 177, y, 5, 36)
        b.text(380, y+6, "5 estrellas", 17, 800)
    b.step(2, 452, "Sumo las estrellas de las tres filas.",
           "Cada fila tiene 5 estrellas. Por eso sumo el 5 tres veces.")
    b.mid(297.5, 534, "5 + 5 + 5 = 15", 27, 900, b.dark)
    b.step(3, 601, "Escribo la misma suma como multiplicación.",
           "Para decir «3 veces 5», escribo 3 × 5.")
    b.result(652, "3 × 5 = 15", "El 3 indica las filas. El 5 indica las estrellas de cada fila.")
    b.end()


def practice(b):
    b.start("Una fila más", "Antes había 3 filas de 5 estrellas. Mira el nuevo dibujo.", "Práctica")
    b.panel(136, 155)
    for i in range(4):
        stars(b, 225.5, 161+i*35, 5, 36)
    b.step(1, 332, "Cuenta las filas.")
    b.equation(76, 377, "Hay", 4, "filas de 5 estrellas.")
    b.step(2, 445, "Suma las estrellas de todas las filas.")
    b.equation(76, 490, "5 + 5 + 5 + 5 =", 20)
    b.step(3, 553, "Escribe el mismo total en la multiplicación.")
    b.equation(76, 595, "4 × 5 =", 20)
    b.solo(647, "Dibuja 3 filas de 4 puntos.")
    b.box(36, 684, 249, 86, 11, WHITE, SOFT, 1)
    if b.solved:
        for i in range(3):
            for j in range(4):
                b.box(110+j*30, 698+i*24, 10, 10, 5, b.dark)
    b.text(318, 703, "¿Cuántos puntos hay?", 15, 800)
    b.equation(318, 745, "3 × 4 =", 12, width=81)
    b.end()
