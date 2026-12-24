"""Independent arithmetic for each printed response box, in reading order."""
from operator import add, sub, mul, floordiv
import re

EXPECTED = {
    "valor-posicional": [3*100, 5*10, 352%10, 5*100],
    "descomponer-con-cero": [4*100, 407//10%10, 400+7, 800+5],
    "comparar-numeros": [367//100, max(6,5), max(367,352), max(583,589)],
    "series-de-diez": [78+10*i for i in range(1,4)]+[185+3*10],
    "puente-al-diez": [10-9, 6-(10-9), 9+6, 7+8],
    "casi-dobles": [7-6, 2*6, 6+7, 8+9],
    "compensar": [63+10, 10-9, 63+9, 87+9],
    "sumar-sin-llevadas": [1+6, 4+3, 41+36, 53+25],
    "sumar-con-llevadas": [8+6, (8+6)%10, (28+36)//10, 28+36, 46+27],
    "restar-sin-prestamo": [7-5, 8-3, 87-35, 96-42],
    "restar-con-prestamo": [13-8, 5-1-2, 53-28, 61-34],
    "restar-con-ceros": [6-1, 10-1, 10, 5-2, 9-4, 10-8, 600-248, 7-1, 10-1, 10, 700-325],
    "filas-iguales": [3+1, 5+5+5+5, 4*5, 3*4],
    "tabla-del-diez": [4*10, 40+10, 5*10, 8*10],
    "tabla-del-seis": [36+6, 42+6, 8*6, 9*6],
    "multiplicar-en-columna": [2*3, 3*3, 32*3, 24*2],
    "multiplicar-con-llevadas": [4*3, (24*3)//10, 24*3, 27*3],
    "reparto-igual": [3, 15//3, 15//3, 16//4],
    "cuantos-grupos": [20-5, 15//5, 20//5, 18//3],
    "division-con-resto": [4*5, 23%5, 23, 19%4],
    "biblioteca": [20-16, 7-4, 16+7, 18+15],
    "comparar-colecciones": [30-27, 43-30, 43-27, 52-35],
    "precio-de-entradas": [4*10, 4*3, 4*13, 5*11],
    "dos-operaciones": [5*8, 40-14, 26+14, 6*7-18],
}
OPS = {"+":add, "−":sub, "×":mul, "÷":floordiv}


def verify_equation(label, answer):
    """Check printed numeric prompts with standard order of operations."""
    if not re.fullmatch(r"\d+(?: [−+×÷] \d+)+ =", label):
        return
    first, *parts = label[:-2].split()
    terms = [int(first)]
    for sign, value in zip(parts[::2], parts[1::2]):
        n = int(value)
        if sign in ("+", "−"):
            terms.append(OPS[sign](0, n))
        else:
            if sign == "÷" and terms[-1] % n:
                raise ValueError(f"Non-integral quotient: {label}")
            terms[-1] = OPS[sign](terms[-1], n)
    if sum(terms) != answer:
        raise ValueError(f"{label} {answer} should be {sum(terms)}")


def verify(slug, answers):
    if answers != EXPECTED[slug]:
        raise ValueError(f"{slug} answer boxes: {answers}, expected {EXPECTED[slug]}")
