# Block Blast!

Proyecto extra voluntario de Fundamentos de Informática (curso 2026–2027,
Universidad de Oviedo).

Puzle de piezas y líneas hecho con **Python 3 + Pygame**.

- **Autores:** Nicolás Hidalgo (UO314360) y Mateo Dionisio Morodo (UO311942)
- **Documentación:** [docs/DOCUMENTACION.md](docs/DOCUMENTACION.md)
- **Presentación:** [presentacion/Block_Blast_PechaKucha.pdf](presentacion/Block_Blast_PechaKucha.pdf)

## Instalación y ejecución

Se recomienda Python 3.10 o superior.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
python -m block_blast.cli
```

También queda disponible el comando `block-blast` después de instalar el proyecto.

Clic en una pieza para cogerla, mover el ratón y clic para soltarla en el tablero.

## Pruebas

```bash
pytest
```

La prueba de humo que simula una partida con SDL dummy se puede ejecutar manualmente:
`python tests/prueba_humo.py`.

## Aportaciones y uso de IA

- **Mateo Dionisio Morodo:** propuso la idea del juego.
- **Nicolás Hidalgo:** definió la estética visual.
- **Programación:** ambos integrantes desarrollaron el código a partes iguales.
- **Claude y ChatGPT:** apoyo para resolver dudas, revisar el código y preparar materiales.

La IA se utilizó como herramienta de apoyo; el desarrollo del proyecto fue realizado por los dos integrantes.
