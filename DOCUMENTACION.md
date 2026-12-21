\---

## title: "Block Blast! · Proyecto extra voluntario de Fundamentos de Informática"

# Block Blast!

**Proyecto extra voluntario · Fundamentos de Informática · Curso 2026–2027**
Universidad de Oviedo · Escuela Politécnica de Ingeniería de Gijón · Grado en Ingeniería Mecánica

|||
|-|-|
|**Autor/a**|Nicolás Hidalgo (UO314360) y Mateo Dionisio Morodo (UO311942)|
|**Repositorio**|https://github.com/nicolasdhg9-ui/trabajo-fundamentos-repositorio.git|
|**Lenguaje**|Python 3.10 o superior + Pygame|
|**Archivo principal**|`BlockBlast/BLOCKBLASTPYGAME.py`|

\---

## 1\. El problema y los objetivos

**Problema.** Quería practicar lo aprendido en la asignatura (listas, funciones, clases, bucles, ficheros) con un programa que no fuera un ejercicio suelto, sino algo que se pudiera *jugar*. El reto es que un videojuego de puzle junta muchas cosas a la vez: guardar piezas con formas distintas, dibujarlas, moverlas con el ratón, comprobar si caben, borrar líneas y llevar la puntuación.

**Objetivos.**

1. Programar una versión jugable del puzle *Block Blast* en Python 3 con gráficos 2D en Pygame.
2. Representar las piezas con datos sencillos (listas) y que la lógica solo las recorra.
3. Guardar la puntuación máxima en un fichero entre partidas.
4. Dejar el código con tipado explícito y una documentación que permita a otra persona ejecutarlo.

## 2\. Funcionalidades

* Tablero de 10×10 casillas en una ventana de 312×640 píxeles.
* Bandeja con **3 piezas** por turno, elegidas al azar (8 tipos, con giros y 5 colores).
* Coger una pieza con el ratón, moverla y soltarla con otro clic; se ajusta a la casilla más cercana.
* Si la pieza se sale del tablero, vuelve a la bandeja. Si pisa casillas ocupadas, sigue pegada al cursor.
* Cada fila o columna completa desaparece y muestra un mensaje.
* Puntuación: **+1** por casilla colocada y **+2** por casilla limpiada (una casilla común a fila y columna cuenta una sola vez).
* Fin de partida cuando ninguna de las 3 piezas cabe; la puntuación se añade al fichero `puntuacion\_maxima` y se muestra el récord.

!\[Estado inicial](img/captura\_inicio.png){ width=30% }
!\[Moviendo una pieza](img/captura\_mover.png){ width=30% }
!\[Pieza colocada](img/captura\_colocada.png){ width=30% }

*Capturas reales del juego: estado inicial, pieza siguiendo al ratón y pieza colocada.*

## 3\. Proceso de diseño

### 3.1. Bocetos iniciales

Antes de programar se plantearon tres bocetos para decidir cómo organizar la pantalla, cómo guardar las piezas y cómo mover una pieza con el ratón. Son bocetos digitales (capturas de imágenes generadas con ayuda de Claude, ver sección 8).

!\[Boceto 1: distribución de la pantalla](img/boceto1\_pantalla.png){ width=45% }

**Aportación al diseño:** fijó las zonas de la pantalla (título, puntos y récord arriba; tablero de 10×10 en el centro; bandeja de 3 piezas abajo) y dejó abierta la pregunta de dónde mostrar los mensajes. Se decidió ponerlos en el centro del tablero, subiendo la fila 15 px y bajando la columna 15 px para que no se tapen.

!\[Boceto 2: piezas en una cuadrícula 3×3](img/boceto2\_piezas.png){ width=75% }

**Aportación al diseño:** de aquí salió la idea clave de los datos: cada pieza vive dentro de una cuadrícula de 3×3 con las casillas numeradas del 0 al 8 (`casilla = fila \* 3 + columna`) y solo se guardan las casillas pintadas. Por ejemplo, la cruz es `\[1, 3, 4, 5, 7]`.

!\[Boceto 3: mover una pieza con el ratón](img/boceto3\_raton.png){ width=75% }

**Aportación al diseño:** definió el ciclo *clic para coger → la pieza sigue al ratón → clic para soltar*, y el problema de a qué casilla ajustarla, resuelto buscando el punto de la cuadrícula más cercano.

### 3.2. Diagramas UML

Los diagramas están hechos con **Mermaid** (el código fuente está en `docs/mermaid/`) y reflejan el código entregado.

**Diagrama de clases.** El programa tiene una sola clase, `Bloque`, que usa los datos del principio del archivo; las funciones la reciben como parámetro y el bucle principal guarda el estado del juego.

!\[Diagrama de clases](img/uml\_clases.png){ width=100% }

**Diagrama de flujo del bucle principal.** Resume lo que ocurre en cada fotograma.

!\[Diagrama de flujo del bucle principal](img/uml\_bucle.png){ width=100% }

**Diagrama de estados de una pieza.** Una pieza pasa de la bandeja a la mano y de ahí al tablero (o vuelve a la bandeja).

!\[Diagrama de estados de una pieza](img/uml\_estados.png){ width=40% }

### 3.3. Decisiones de diseño

|Decisión|Motivo|
|-|-|
|Piezas como listas de números 0–8|Muy simple de leer y de recorrer; añadir una pieza nueva es añadir una lista.|
|`random.choices` con pesos|Las piezas pequeñas (una, dos casillas) salen poco; la L y la esquina, más.|
|Tablero como lista de listas con `None` o `(True, color)`|Una casilla vacía es `None`; una ocupada guarda su color para dibujarla.|
|Matriz `bloques\_a\_limpiar` de 0 y 1|Permite marcar filas y columnas a la vez y contar una sola vez las casillas que se cruzan.|
|Puntuación en un fichero de texto|Una puntuación por línea; el récord es el `max` de todas.|

## 4\. Tipado explícito

El código usa anotaciones de tipo en parámetros y retornos de funciones y métodos, en los atributos de la clase y en las variables relevantes, con el formato `variable: tipo = valor`. Para acortar se definieron dos alias:

```python
Color = tuple\[int, int, int]
CasillaColocada = Optional\[tuple\[bool, Color]]
```

El tipado se comprobó con `mypy` (ver sección 6). Para que `mypy` no diera errores hubo que renombrar algunas variables de bucle que reutilizaban un mismo nombre para tipos distintos (por ejemplo, `bloque` se usaba para un `Bloque` y para elementos de una fila del tablero); el comportamiento del juego no cambia.

## 5\. Cómo ejecutar la aplicación

Requisitos: Python 3.10 o superior.

```bash
cd BlockBlast
python -m venv .venv            # opcional pero recomendado
# Windows:  .venv\\Scripts\\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python BLOCKBLASTPYGAME.py
```

**Cómo se juega:** clic sobre una pieza de la bandeja para cogerla, mover el ratón por el tablero y clic para soltarla. La carpeta del entorno virtual no se incluye en la entrega.

## 6\. Pruebas realizadas

**Pruebas automáticas** (ejecutadas durante el desarrollo de esta versión):

|Prueba|Cómo se ejecuta|Resultado|
|-|-|-|
|Comprobación de tipos|`python -m mypy BLOCKBLASTPYGAME.py`|Sin errores|
|Prueba de humo sin ventana: arrancar, coger una pieza, colocarla, cerrar y comprobar que se guarda la puntuación|`python tests/prueba\_humo.py`|Correcta: se guardó una puntuación mayor que 0|

**Pruebas manuales** (revisa y marca las que compruebes tú jugando):

|Caso|Resultado esperado|Hecha|
|-|-|-|
|Soltar una pieza fuera del tablero|Vuelve a la bandeja|☐|
|Soltar una pieza sobre casillas ocupadas|Sigue pegada al cursor|☐|
|Completar una fila|Desaparece, aparece "¡Fila completada!" y suma +2 por casilla|☐|
|Completar una columna|Desaparece, aparece "¡Columna completada!"|☐|
|Completar una fila y una columna a la vez|La casilla común cuenta una sola vez|☐|
|Llenar el tablero hasta que ninguna pieza quepa|Aparece "FIN DEL JUEGO" y se bloquean los clics|☐|
|Jugar dos partidas seguidas|El récord se actualiza con la mayor puntuación|☐|

## 7\. Limitaciones conocidas

* No se puede girar una pieza: el giro se elige al azar al crearla.
* No hay botón de reinicio: para jugar otra partida hay que volver a ejecutar el programa.
* La puntuación solo se guarda al terminar o cerrar la ventana.
* El bucle no limita los fotogramas por segundo (no usa `Clock`), por lo que el tiempo del mensaje de fin de partida (4000 ciclos) depende de la velocidad del ordenador.
* El fichero `puntuacion\_maxima` se crea en la carpeta desde la que se ejecuta el programa; si se edita a mano y queda una línea en blanco, el programa falla al leerlo.
* No hay sonido ni animaciones.

## 8\. Uso de herramientas de IA y recursos externos

**Herramientas de IA.** Se utilizó **Claude (Anthropic)** como apoyo para: añadir las anotaciones de tipo al código, generar la prueba de humo, preparar los diagramas Mermaid, generar los bocetos digitales de la sección 3.1, redactar este documento y reorganizar la presentación al formato PechaKucha.

### 8.1. Aportaciones de los integrantes

* **Mateo Dionisio Morodo:** propuso la idea original del juego y participó en la programación.
* **Nicolás Hidalgo:** se encargó de pensar y definir la estética visual del juego y participó en la programación.
* **Desarrollo conjunto:** Nicolás y Mateo realizaron el código a partes iguales, colaborando en la implementación de las funcionalidades y en la resolución de los problemas que surgieron durante el desarrollo.

### 8.2. Uso de herramientas de inteligencia artificial

* **Claude:** se utilizó como apoyo para el diseño de la presentación y para resolver dudas sobre el código. Ayudó a revisar qué partes estaban bien o necesitaban correcciones y a encontrar soluciones cuando el equipo se quedaba atascado.
* **ChatGPT:** se utilizó para dar los últimos retoques al proyecto y aportar un punto de vista diferente sobre el resultado final.

Las herramientas de IA se emplearon como apoyo durante el proceso; la idea del juego, las decisiones de diseño y la programación fueron responsabilidad de los dos integrantes.

**Recursos externos.**

* Python 3 y la biblioteca [Pygame](https://www.pygame.org/) (licencia LGPL).
* Fuente `freesansbold.ttf`, incluida con Pygame.
* Mermaid ([mermaid.js.org](https://mermaid.js.org/)) para los diagramas UML.
* Apuntes de Fundamentos de Informática (Universidad de Oviedo).

## 9\. Estructura de la entrega

```text
UO314360\_UO311942\_FI\_PROYECTO\_EXTRA/
├── README.md
├── BlockBlast/
│   ├── BLOCKBLASTPYGAME.py
│   ├── requirements.txt
│   └── tests/prueba\_humo.py
├── docs/
│   ├── DOCUMENTACION.md
│   ├── DOCUMENTACION.pdf
│   ├── img/        (bocetos, capturas y diagramas)
│   └── mermaid/    (código fuente de los diagramas)
└── presentacion/
    └── Block\_Blast\_PechaKucha.pdf
```

