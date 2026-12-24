from cantidad import NUMBERS, MENTAL
from operaciones import SUM, SUBTRACTION, MULTIPLY
from situaciones import DIVIDE, PROBLEMS
from templates import pages
from model import LEVELS, TOPICS

CATALOG = {
    "numeracion": NUMBERS, "calculo": MENTAL, "sumas": SUM,
    "restas": SUBTRACTION, "multiplicacion": MULTIPLY,
    "division": DIVIDE, "problemas": PROBLEMS,
}


SPECIAL = {
    "restar-con-ceros": (
        "¿Cómo se resta 237 de 500 si no hay unidades sueltas?",
        "Cambia una de las cinco centenas por diez decenas. Aún tienes cuatro centenas enteras.",
        "Cambia una de las diez decenas por diez unidades. Quedan nueve decenas y el total sigue siendo 400 + 90 + 10 = 500.",
        "Quita dos centenas, tres decenas y siete unidades. Quedan 263. Comprueba que 263 + 237 = 500.",
    ),
    "sumar-con-llevadas": (
        "¿Qué representa el 1 que llevamos al sumar 47 + 38?",
        "Separa las decenas de las unidades. Primero junta 7 y 8 para obtener 15 unidades.",
        "Rodea diez estrellas. Ese grupo se convierte en una decena y quedan cinco unidades sueltas.",
        "Suma la decena nueva a las cuatro y las tres que ya tenías. Ocho decenas y cinco unidades forman el 85.",
    ),
    "filas-iguales": (
        "¿Por qué tres filas de cinco estrellas se escriben como 3 × 5?",
        "Cuenta las estrellas de una fila. Comprueba que las otras dos tienen la misma cantidad.",
        "Di cinco al recorrer cada fila. Escribe 5 + 5 + 5 = 15.",
        "El primer factor cuenta las filas y el segundo, las estrellas que tiene cada una. Por eso 3 × 5 = 15.",
    ),
}


KEYWORDS = {
    "filas-iguales": "tablas factores suma repetida",
    "tabla-del-diez": "tablas decenas",
    "tabla-del-seis": "tablas patrones",
    "valor-posicional": "unidades decenas centenas",
    "restar-con-prestamo": "restas con llevadas reagrupar",
    "restar-con-ceros": "restas con llevadas prestamos reagrupar",
    "sumar-sin-llevadas": "suma en columna",
    "division-con-resto": "dividir sobrantes",
    "reparto-igual": "division exacta dividir reparto",
    "cuantos-grupos": "dividir agrupaciones",
    "descomponer-con-cero": "descomposicion valor posicional",
    "multiplicar-en-columna": "multiplicaciones por escrito",
    "multiplicar-con-llevadas": "multiplicaciones por escrito",
}


def explanation(item):
    if item.slug in SPECIAL:
        return SPECIAL[item.slug]
    e = item.example
    return (e.intro, " ".join(e.observe), " ".join((*e.reason, e.calculation))+".",
            " ".join((*e.conclude, e.result.rstrip(".")+".")))


def metadata():
    entries = []
    for key, items in CATALOG.items():
        for item in items:
            examples, practice = pages(item)
            slug = item.slug
            keywords = (slug.replace("-", " ")+" "+KEYWORDS.get(slug, "")).strip()
            files = dict(page=slug+".html", sheet=slug+".pdf", answers=slug+"-soluciones.pdf", thumbnail=slug+".webp")
            entries.append(dict(slug=item.slug, title=item.title, topic=key, goal=item.goal,
                                tip=item.tip, level=LEVELS[item.level-1], locale="es",
                                sheets=len(examples)+len(practice), keys=len(practice),
                                explanation=explanation(item), files=files, keywords=keywords))
    return dict(locale="es", topics={k: v[0] for k,v in TOPICS.items()}, levels=LEVELS, items=entries)
