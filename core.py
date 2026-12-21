"""Punto de acceso a la ejecución del videojuego."""
from pathlib import Path
import runpy

GAME_FILE = Path(__file__).with_name("_game.py")


def main() -> None:
    """Inicia el videojuego Block Blast!."""
    runpy.run_path(str(GAME_FILE), run_name="__main__")
