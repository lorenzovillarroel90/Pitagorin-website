"""Separar el cambio de bloques de la acción de quitar."""
from dibujo import SOFT
from dibujos import plate, rod, blocks


def exchange(b):
    b.start("¿Cómo empiezo 500 − 237?", "En 237 hay 7 unidades. En 500 no hay ninguna suelta.", "Ejemplo")
    b.step(1, 156, "Empiezo con 5 centenas.",
           "Cada placa es una centena. Tiene 100 unidades.")
    for i in range(5):
        cx = 126 + 86*i
        plate(b, cx, 235, 63)
        b.mid(cx, 291, "100", 17, 900, b.dark)
    b.step(2, 343, "Cambio una placa por 10 barras.",
           "Cada barra tiene 10 unidades. Es una decena.")
    b.panel(385, 110)
    plate(b, 138, 427, 59)
    b.arrow(198, 427, 247)
    blocks(b, "decenas", 10, 391, 427, compact=True)
    b.mid(138, 482, "1 centena", 15, 900, b.dark)
    b.mid(391, 482, "10 decenas", 15, 900, b.dark)
    b.text(76, 522, "Me quedan 4 placas enteras. Son 400 unidades.", 15.5, 800)
    b.step(3, 572, "Cambio una barra por 10 unidades sueltas.",
           "Me quedan 9 de las 10 barras. Son 90 unidades.")
    b.panel(615, 104)
    rod(b, 138, 653, 49)
    b.arrow(198, 653, 247)
    blocks(b, "unidades", 10, 391, 653, compact=True)
    b.mid(138, 704, "1 decena", 15, 900, b.dark)
    b.mid(391, 704, "10 unidades", 15, 900, b.dark)
    b.mid(297.5, 745, "400 + 90 + 10 = 500", 19, 900, b.dark)
    b.mid(297.5, 768, "Sigo teniendo 500. Pasa la hoja para restar.", 14.5, 800)
    b.end()


def remove(b):
    b.start("Ahora resto 500 − 237", "Ya tengo 4 centenas, 9 decenas y 10 unidades.", "Ejemplo")
    b.panel(134, 55)
    b.mid(297.5, 168, "237 tiene 2 centenas, 3 decenas y 7 unidades.", 17, 900, b.dark)
    for i, (kind, n, take) in enumerate([("centenas",4,2), ("decenas",9,3), ("unidades",10,7)]):
        y = 229 + i*135
        b.step(i+1, y, f"De {n} {kind}, quito {take}.")
        blocks(b, kind, n, 232, y+57, take)
        b.mid(462, y+54, f"{n} − {take} = {n-take}", 19.5, 900, b.dark)
        b.mid(462, y+77, f"Quedan {n-take} {kind}.", 13.8, 800)
    b.text(52, 632, "Me quedan 2 centenas, 6 decenas y 3 unidades.", 17, 800)
    b.result(654, "500 − 237 = 263")
    b.mid(297.5, 750, "Si vuelvo a sumar lo que quité, recupero el 500.   263 + 237 = 500", 14.5, 800)
    b.end()


def guided(b):
    b.start("Prueba con 600 − 248", "Tacha los bloques que quitas. Cuenta los que quedan.", "Con ayuda")
    b.panel(134, 132)
    b.text(54, 163, "Así ha quedado el 600.", 17, 900, b.dark)
    b.text(54, 193, "Cambiaste una placa por 10 barras. Quedan 5 placas.", 15, 800)
    b.text(54, 220, "Cambiaste una barra por 10 unidades. Quedan 9 barras.", 15, 800)
    b.text(54, 248, "Ahora te toca quitar 248.", 14.5, 600, SOFT)
    for i, (kind, n, take) in enumerate([("centenas",5,2), ("decenas",9,4), ("unidades",10,8)]):
        y = 315+i*127
        b.step(i+1, y, f"Tacha {take} {kind}.")
        blocks(b, kind, n, 210, y+54, take if b.solved else 0)
        b.mid(460, y+32, "¿Cuántas quedan?", 14.5, 800)
        b.answer(460, y+65, n-take)
    b.step(4, 700, "Escribe las tres cifras en el orden de los pasos.")
    b.equation(76, 744, "600 − 248 =", 352, width=111, size=22)
    b.end()


def independent(b):
    b.start("Resuelve 700 − 325", "Haz los dos cambios como en el ejemplo, esta vez sin dibujos.", "Ahora tú")
    b.step(1, 160, "Prepara el 700.",
           "Después de los dos cambios, ¿cuántos bloques tienes de cada tipo?")
    for i, (name, value) in enumerate([("Centenas", 6), ("Decenas", 9), ("Unidades", 10)]):
        y = 233+i*57
        b.text(82, y+6, name, 18, 800)
        b.answer(245, y, value, 84)
    b.step(2, 419, "Resta 325. Haz aquí tus cuentas.")
    b.work(446, 133, ["Centenas      6 − 3 = 3", "Decenas       9 − 2 = 7", "Unidades      10 − 5 = 5"])
    b.equation(76, 620, "700 − 325 =", 375, width=119, size=23)
    b.step(3, 691, "Comprueba tu resultado.",
           "Súmale 325. Si recuperas el 700, lo has hecho bien.")
    b.line(76, 764, 529, 764, SOFT, 1.15)
    if b.solved:
        b.text(82, 755, "375 + 325 = 700", 20, 900, b.dark)
    b.end()


def regroup(b):
    b.start("Prepara el 600", "Antes de restar 248, consigue unidades sueltas.", "Con ayuda")
    b.step(1, 159, "Cambia una placa por 10 barras.", "Tacha solo la placa que vas a cambiar.")
    blocks(b, "centenas", 6, 287, 238, int(b.solved))
    b.equation(76, 305, "6 − 1 =", 5, "placas enteras")
    b.step(2, 381, "Ahora cambia una barra por 10 unidades.", "Tacha una de las 10 barras que has conseguido.")
    blocks(b, "decenas", 10, 289, 466, int(b.solved))
    b.equation(76, 537, "10 − 1 =", 9, "barras enteras")
    b.step(3, 617, "Cuenta las unidades de esa barra.")
    blocks(b, "unidades", 10, 289, 663)
    b.equation(76, 720, "Tengo", 10, "unidades sueltas.")
    b.mid(297, 765, "El valor sigue siendo 600. En la hoja siguiente ya puedes restar.", 14, 800)
    b.end()
