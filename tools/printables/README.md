# Biblioteca imprimible

Los originales editables son las definiciones de cada actividad y los dibujos vectoriales de esta carpeta. No se modifica la aplicación. La web que recibe el visitante solo necesita HTML, CSS, JS y archivos estáticos. Las dependencias de maquetación se usan en local.

## Regenerar desde la raíz de Pitagorin-website

Se ha usado Python 3.12 con las versiones de `requirements.txt` y Poppler (`pdftoppm` en el PATH). Usa un entorno virtual externo al sitio. Para disponer de las mismas vistas previas de revisión que las de los PDF, define una carpeta de salida fuera del repositorio.

```sh
python3 -m venv "$HOME/.venvs/pitagorin-imprimir"
source "$HOME/.venvs/pitagorin-imprimir/bin/activate"
python -m pip install -r tools/printables/requirements.txt
export PITAGORIN_REVIEW="$HOME/Documents/Pitagorin-Biblioteca-Revision"
python tools/printables/generate.py
python tools/build_locales.py
python tools/printables/package.py "$PITAGORIN_REVIEW"
```

El primer comando de generación produce en `website/es/recursos/` las fichas, sus claves, la guía, los cuadernos por bloque, las miniaturas WebP y `catalogo.json`. Si se define `PITAGORIN_REVIEW`, también escribe en ella un PNG por página individual y un registro de las respuestas. Los cuadernos reutilizan las páginas individuales y su numeración local, para que se puedan separar por actividad. El constructor de idiomas consume el catálogo ya generado sin importar dependencias de maquetación. El último comando crea un índice local y un ZIP portátil con un índice relativo y los PDF. El ZIP no se despliega.

## Editar y ampliar

- `cantidad.py`, `operaciones.py` y `situaciones.py` contienen los temas y las actividades. Cada definición reúne objetivo, orientación al adulto, ejemplo, práctica y reto. El orden de cada bloque determina el orden del cuaderno.
- `model.py` declara los campos, los bloques y la progresión inicial, intermedia y avanzada. Son orientaciones didácticas, no equivalencias de curso. `catalog.py` describe el material en español, las palabras de búsqueda y los pasos que se leen en la web.
- `dibujo.py` contiene la maquetación, `dibujos.py` los bloques de base diez y las estrellas, y `diagrams.py` los modelos matemáticos. `templates.py` compone las hojas. Suma con llevada, resta con ceros y filas iguales usan una secuencia específica en `suma.py`, `resta.py` y `tablas.py`. Las claves usan exactamente las mismas tareas que el alumno.
- `guide.py` agrupa los consejos en una guía para adultos. Las ilustraciones proceden de los recursos de Pitagorin de la V2 y se comparten con la web en `website/assets/recursos/`. La tipografía Nunito se incluye con su licencia OFL en `Recursos/`.
- Para añadir una ficha, dale un slug único, inclúyela en su bloque y calcula de manera independiente los valores esperados en `checks.py`. El generador rechaza cajas que no concuerdan con la clave, operaciones numéricas directas erróneas y texto que sale del área de impresión. Una respuesta en prosa, el dibujo o su interpretación requieren además inspección visual. Al retirar una ficha, retira explícitamente sus archivos generados y revisa las rutas enlazadas.
- Los idiomas disponibles se registran en `tools/resources.py`. Por ahora hay un solo catálogo, en español. Una nueva traducción requiere sus propios materiales, textos de navegación, descripciones, rutas y enlaces recíprocos. No reutilices una URL española como si fuese una ficha traducida.

## Revisión local

Desde la raíz, ejecuta `python3 -m http.server 8642 --bind 127.0.0.1 --directory website` y abre <http://127.0.0.1:8642/es/recursos/>. Sigue el plan de QA del sitio. Comprueba los resultados de todos los niveles y temas, una combinación vacía, la búsqueda sin tildes, el reinicio, la navegación sin JS y las descargas individuales y agrupadas. Inspecciona los PNG de cada página y algunas copias en gris. La validación digital no sustituye las pruebas de impresión o de aula.
