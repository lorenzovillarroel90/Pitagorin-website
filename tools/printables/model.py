"""One definition per resource. Keep worked reasoning, practice and teaching notes together."""
from dataclasses import dataclass

TOPICS = {
    "numeracion": ("Numeración", 1),
    "calculo": ("Cálculo mental", 3),
    "sumas": ("Sumas", 1),
    "restas": ("Restas", 2),
    "multiplicacion": ("Multiplicación", 3),
    "division": ("División", 2),
    "problemas": ("Problemas", 1),
}
LEVELS = ("Inicial", "Intermedio", "Avanzado")


@dataclass(frozen=True)
class Example:
    intro: str
    visual: tuple
    observe: tuple[str, str]
    reason: tuple[str, str]
    calculation: str
    conclude: tuple[str, str]
    result: str
    reminder: str


@dataclass(frozen=True)
class Task:
    instruction: str
    label: str
    answer: int
    unit: str = ""


@dataclass(frozen=True)
class Practice:
    title: str
    situation: str
    steps: tuple[Task, Task, Task]
    challenge: str
    question: Task
    working: tuple[str, str]


@dataclass(frozen=True)
class Lesson:
    slug: str
    level: int
    title: str
    goal: str
    tip: str
    example: Example | None = None
    practice: Practice | None = None
