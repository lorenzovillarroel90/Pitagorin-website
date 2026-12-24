---
name: pitagorin-fichas
description: Crea, edita, traduce o revisa fichas imprimibles de matemáticas de Primaria, cuadernos y solucionarios de la biblioteca Recursos de Pitagorin. Úsala también para integrar sus PDF y vistas previas en la web. Excluye el generador de PDF de la app y las traducciones generales de la interfaz.
---

# Fichas de Pitagorin

Trabaja en la raíz de `Pitagorin-website` (habitualmente `~/Pitagorin-website`), incluso si el hilo empieza en iOS. Resuelve los enlaces desde la ubicación real de esta guía en el repositorio web. Lee la [guía del generador](../../../tools/printables/README.md) y, para cambios web, las [instrucciones del sitio](../../../website/AGENTS.md). Comprueba rama, cambios locales y alcance. Distingue un borrador local de un cambio para publicar. Un push que incluya `website/**` en `master` [despliega el sitio](../../../.github/workflows/deploy-pages.yml).

## Diseña el aprendizaje

- Elige un objetivo observable y un nivel según lo que el niño ya sabe. Revisa una lección cercana y sus dos PDF. La nueva actividad debe aportar una estrategia, dificultad o representación útil.
- Muestra un ejemplo visual resuelto de arriba abajo. Da una instrucción breve por paso, explica por qué funciona y coloca el hueco junto a la pregunta. Presenta las abreviaturas antes de usarlas. Retira las ayudas poco a poco hasta un reto autónomo.
- En una resta como 500 − 237, muestra primero cómo cambiar una centena por diez decenas. En otro paso cambia una decena por diez unidades. Haz visible que 400 + 90 + 10 sigue siendo 500. Guía ambos cambios antes de pedir la resta sin apoyo. Comprueba con la suma inversa.
- Reserva pistas para adultos y soluciones en documentos separados. Mantén la ficha autónoma, sin anuncios, registro, datos de menores ni necesidad de abrir la aplicación.

## Edita una sola fuente

Dentro de [tools/printables](../../../tools/printables/), parte de [model.py](../../../tools/printables/model.py) y del bloque correspondiente en `cantidad.py`, `operaciones.py` o `situaciones.py`. Conserva los identificadores y enlaces publicados.

1. Define una vez el identificador, bloque, nivel, operandos, pasos, resultados y parámetros del dibujo. Calcula las respuestas con esos datos. Mantén la lógica fuera de las coordenadas, la prosa y el idioma. Por ejemplo, de filas y elementos por fila se deducen el dibujo, la suma repetida y el producto.
2. Separa los textos por idioma y clave estable, con marcadores con nombre para los valores. Incluye objetivo, consejo, unidades, enunciados, etiquetas y explicaciones. Compón con ellos los tipos existentes `Lesson`, `Example`, `Practice` y `Task`. Aplica esta separación al material que cambies sin migrar otras fichas.
3. Incorpora la lección una vez a su lista en [CATALOG](../../../tools/printables/catalog.py). El orden determina el cuaderno. Deriva la explicación web y la guía de esos mismos datos. La práctica y la clave recorren las mismas tareas en el mismo orden. Usa `Book.solved` para revelar las respuestas. Evita editar PDF, miniaturas, HTML generado o `catalogo.json` a mano.

## Elige el motor

**Python y ReportLab por defecto.** Reutiliza [templates.pages](../../../tools/printables/templates.py), `Book` en `dibujo.py`, los dibujos de `dibujos.py` y `diagrams.py`, Nunito, la marca y las mascotas de [assets/recursos](../../../website/assets/recursos/). Para más pasos, divide la secuencia en páginas antes de reducir la letra. Consulta `resta.py` si la plantilla común se queda corta. En las excepciones revisa también `templates.SPECIAL`, `COLUMNS` y `catalog.SPECIAL` por si contienen valores o textos propios.

**LaTeX solo ante una limitación concreta.** Explica qué parte resulta poco razonable con ReportLab, por ejemplo una composición matemática multinivel difícil de alinear. Usa TikZ solo si el diagrama lo requiere. El generador actual carece de ese motor. Si hace falta, genera el TeX desde los mismos datos y textos, escapa los valores, compila en una carpeta temporal y documenta dependencias y comando reproducible. Conserva el contrato de páginas, claves, cuadernos, miniaturas y controles de respuestas. Evita mantener un segundo original por idioma o una clave manual.

## Traduce sin duplicar operaciones

Hoy solo hay una biblioteca en español. La web multilingüe y el catálogo de fichas tienen coberturas distintas. Para una traducción parcial, entrega un borrador local. Comprueba que coincidan identificadores, cantidades, huecos, resultados y marcadores. Revisa plurales, notación, glifos y longitud después de maquetar.

Para incorporar otro idioma a la web, parametriza también los textos fijos de plantillas, dibujos y guía, el idioma del PDF en `dibujo.py`, el locale de `catalog.metadata()` y el destino de `generate.py`. Revisa [resources.py](../../../tools/resources.py) y [build_locales.py](../../../tools/build_locales.py) junto con la navegación y los filtros. Añade a `LIBRARIES` solo rutas con materiales y textos propios. Verifica canonical, hreflang recíprocos entre equivalentes reales y sitemap. Identifica como españoles los enlaces a la biblioteca española.

## Regenera y comprueba

- En [checks.py](../../../tools/printables/checks.py), calcula `EXPECTED[slug]` de forma independiente, en orden de lectura, incluidos los resultados intermedios. Usa otra estrategia o la operación inversa. No copies `Task.answer` ni importes el cálculo de producción. `verify_equation` solo cubre ciertas etiquetas numéricas. Recalcula también ejemplos, dibujos, problemas y explicaciones de la web.
- Sigue los [comandos mantenidos](../../../tools/printables/README.md) con Python, las dependencias fijadas y Poppler. Ejecuta `python tools/printables/generate.py` antes de `python tools/build_locales.py`. Para un borrador usa una copia de trabajo aislada. **`PITAGORIN_REVIEW` añade PNG y respuestas, pero el generador sigue escribiendo toda la biblioteca en `website/es/recursos/`**. Revisa el diff y conserva solo los cambios previstos.
- Inspecciona los renderizados de cada página afectada en color y en gris. Comprueba A4, márgenes, legibilidad para la edad, contraste sin depender del color, espacio real para escribir y ausencia de pistas involuntarias. Sigue cada paso como alumno. ¿Qué hago ahora, dónde escribo y por qué? Coteja cada hueco con la clave y comprueba el orden en los cuadernos.
- Desde el [servidor local](../../../website/README.md) entra en `/es/recursos/` o la ruta del idioma generado. Sigue el [plan de QA web](../../../website/QA_PLAN.md). Prueba filtros, detalle, miniatura y descargas de ficha, clave, cuaderno y guía en móvil y escritorio. Contrasta los archivos con `items[].files` del catálogo.
- Entrega rutas de los originales y salidas, motor elegido, idiomas disponibles, comprobaciones y límites. Distingue revisión digital, impresión física y uso real en el aula.
