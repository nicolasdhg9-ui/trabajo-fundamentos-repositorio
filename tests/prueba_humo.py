"""Prueba de humo: ejecuta el juego sin ventana (SDL dummy) y simula ratón.

Uso (desde la carpeta BlockBlast):
    python tests/prueba_humo.py
Comprueba que el juego arranca, que se puede coger y colocar una pieza,
que suma puntos y que al cerrar guarda la puntuación en un archivo.
"""
import os
import runpy
import tempfile
import threading
import time

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame

RUTA_JUEGO: str = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "block_blast", "_game.py")


def simular_partida() -> None:
    time.sleep(1.0)
    # 1) clic sobre la primera pieza de la bandeja
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(55, 534), button=1))
    time.sleep(0.2)
    # 2) mover el ratón al tablero
    pygame.event.post(pygame.event.Event(pygame.MOUSEMOTION, pos=(100, 250), rel=(0, 0), buttons=(0, 0, 0)))
    time.sleep(0.2)
    # 3) clic para soltar la pieza en el tablero
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(100, 250), button=1))
    time.sleep(0.5)
    # 4) cerrar la ventana
    pygame.event.post(pygame.event.Event(pygame.QUIT))


carpeta_original: str = os.getcwd()
with tempfile.TemporaryDirectory() as carpeta_temporal:
    os.chdir(carpeta_temporal)
    hilo: threading.Thread = threading.Thread(target=simular_partida)
    hilo.start()
    runpy.run_path(os.path.join(carpeta_original, RUTA_JUEGO), run_name="__main__")
    hilo.join()
    with open("puntuacion_maxima") as archivo:
        lineas: list[str] = archivo.read().split()
    os.chdir(carpeta_original)

assert len(lineas) == 1, "debería haberse guardado una puntuación"
puntos: int = int(lineas[0])
assert puntos > 0, "colocar una pieza debe sumar puntos"
print(f"OK: partida simulada, puntuación guardada = {puntos}")
