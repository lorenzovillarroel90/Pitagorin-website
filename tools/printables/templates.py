"""Progressive disclosure on paper. The practice sheet doubles as the answer key."""
from dibujo import INK
import diagrams
import suma
import resta
import tablas

COLUMNS = {
    "sumar-sin-llevadas": (53, "+", 25, 0),
    "multiplicar-en-columna": (24, "×", 2, 0),
    "multiplicar-con-llevadas": (27, "×", 3, 2),
}

SPECIAL = {
    "sumar-con-llevadas": ((suma.example,), (suma.practice,)),
    "restar-con-ceros": ((resta.exchange, resta.remove), (resta.regroup, resta.guided, resta.independent)),
    "filas-iguales": ((tablas.example,), (tablas.practice,)),
}


def example(b):
    e = b.item.example
    b.start(b.item.title, e.intro, "Ejemplo")
    b.step(1, 157, *e.observe)
    b.panel(201, 154)
    draw, *args = e.visual
    draw(b, *args)
    b.step(2, 403, *e.reason)
    b.fit(297, 486, e.calculation, 24, 900, b.dark, 480, "middle")
    b.step(3, 558, *e.conclude)
    b.panel(625, 117)
    b.fit(297, 675, e.result, 24, 900, b.dark, 485, "middle")
    b.fit(297, 714, e.reminder, 15, 800, INK, 485, "middle")
    b.end()


def practice(b):
    p = b.item.practice
    b.start(p.title, p.situation, "Práctica")
    for n, task in enumerate(p.steps):
        y = 159+n*122
        b.step(n+1, y, task.instruction)
        b.equation(76, y+50, task.label, task.answer, task.unit, width=92)
    b.solo(525, p.challenge)
    b.fit(36, 579, p.question.instruction, 16.5, 800, INK, 521)
    b.work(598, 96, p.working)
    if b.solved and b.item.slug in COLUMNS:
        left, op, right, carry = COLUMNS[b.item.slug]
        diagrams.column_key(b, left, op, right, p.question.answer, carry)
    b.equation(52, 740, p.question.label, p.question.answer, p.question.unit, width=109)
    b.end()


def pages(lesson):
    return SPECIAL.get(lesson.slug, ((example,), (practice,)))
