"""De diez unidades a una decena. Las estrellas representan las unidades."""
from dibujo import SOFT, WARM
from dibujos import group_ten


def example(b):
    b.start("¿Cómo sumo 47 + 38?", "Mira el ejemplo. Cada estrella vale una unidad.", "Ejemplo")
    b.step(1, 158, "Separo las decenas y las unidades.",
           "Una decena es un grupo de 10 unidades.")
    b.panel(202, 97)
    for y, a, units in [(240, 4, 7), (279, 3, 8)]:
        b.text(90, y, f"{a}{units}", 23, 900, b.dark)
        b.arrow(137, y-7, 169)
        b.text(191, y, f"{a} decenas y {units} unidades", 20, 800)
    b.step(2, 345, "Junto las unidades y rodeo 10.")
    b.text(76, 378, "7 + 8 = 15 unidades", 20, 900, b.dark)
    group_ten(b, 155, 417, 5, 7)
    b.mid(211, 495, "1 decena nueva", 15.5, 900, b.dark)
    b.mid(387, 495, "5 unidades sueltas", 15.5, 900, b.dark)
    b.step(3, 550, "El 1 que llevo vale una decena.",
           "A las 4 decenas y las 3 decenas les sumo la que acabo de formar.")
    b.panel(595, 69)
    b.text(169, 639, "4 + 3 +", 24, 900)
    b.box(258, 608, 35, 42, 9, WARM)
    b.mid(275.5, 638, "1", 24, 900)
    b.text(303, 639, "= 8 decenas", 23, 900)
    b.mid(297.5, 707, "8 decenas y 5 unidades forman el 85.", 17, 800)
    b.mid(297.5, 750, "47 + 38 = 85", 27, 900, b.dark)
    b.end()


def practice(b):
    b.start("Suma 28 + 36", "Sigue los pasos. Escribe un número en cada recuadro.", "Práctica")
    b.step(1, 159, "Suma las unidades.")
    b.equation(76, 206, "8 + 6 =", 14, "unidades")
    b.step(2, 270, "Rodea 10 estrellas para formar una decena.")
    group_ten(b, 96, 309, 4, 8, False)
    b.text(76, 393, "¿Cuántas quedan sueltas?", 17, 800)
    b.answer(352, 387, 4)
    b.step(3, 452, "Suma las decenas, incluida la nueva.")
    b.equation(76, 496, "2 + 3 + 1 =", 6, "decenas")
    b.step(4, 555, "Escribe primero las decenas y luego las unidades.")
    b.equation(76, 596, "28 + 36 =", 64, width=93)
    b.solo(649, "Resuelve otra suma.")
    b.equation(62, 722, "46 + 27 =", 73, width=90, size=22)
    b.text(316, 700, "Espacio para tus cuentas", 13, 800, SOFT)
    for i, line in enumerate(["6 + 7 = 13", "4 + 2 + 1 = 7"]):
        y = 732 + i*31
        b.line(316, y, 553, y, SOFT, .8, [2,3])
        if b.solved:
            b.text(321, y-6, line, 16, 800, b.dark)
    b.end()
