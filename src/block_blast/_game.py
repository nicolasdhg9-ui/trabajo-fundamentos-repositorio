import pygame
import random
from typing import Optional

pygame.init()

# Alias de tipos para que las anotaciones sean más cortas
Color = tuple[int, int, int]
CasillaColocada = Optional[tuple[bool, Color]]

bloques: list[list[list[int]]] = [
    [[1, 3, 4, 5], [0, 3, 4, 6], [0, 1, 2, 4], [1, 3, 4, 7]],  # uno sobre tres
    [[0, 1, 3, 4]], # mini cuadrado
    [[0, 3, 4, 5], [0, 1, 3, 6], [0, 1, 2, 5], [1, 4, 6, 7]], # forma de L
    [[0, 3, 4], [0, 1, 3], [0, 1, 4], [1, 3, 4]], # mini esquina
    [[1, 3, 4, 5, 7]], # cruz
    [[0]], # uno
    [[0, 1], [0, 3]], # dos
    [[0, 1, 2], [0, 3, 6]] # tres
]

pesos: list[int] = [2, 3, 4, 4, 2, 1, 1, 3]

colores_bloque: list[Color] = [
    (77, 238, 234),
    (116, 238, 21),
    (255, 231, 0),
    (247, 127, 255),
    (252, 119, 121),
]

class Bloque:
    def __init__(self, bloque_x: int, bloque_y: int) -> None:
        self.x: int = bloque_x
        self.y: int = bloque_y
        self.tamano: int = tamano_cuadricula
        self.tipo: int = random.choices(range(len(bloques)), pesos)[0]
        self.rotacion: int = random.randint(0, len(bloques[self.tipo]) - 1)
        self.color: Color = random.choice(colores_bloque)

    def forma(self) -> list[int]:
        return bloques[self.tipo][self.rotacion]

def dibujar_bloque(bloque: Bloque) -> None:
    for y in range(3):
        for x in range(3):
            if y * 3 + x in bloque.forma():
                pygame.draw.rect(pantalla, bloque.color, [bloque.x + (x * bloque.tamano), bloque.y + (y * bloque.tamano), bloque.tamano, bloque.tamano])

def dibujar_cuadricula(tamano_bloque: int) -> tuple[list[list[int]], int, int, int, int]:
    ancho_cuadricula: int = pantalla.get_width()
    alto_cuadricula: int = pantalla.get_height() // 2

    ncols: int = ancho_cuadricula // tamano_bloque
    nfilas: int = alto_cuadricula // tamano_bloque


    hueco_x: int = (ancho_cuadricula - ncols * tamano_bloque) // 2
    hueco_y: int = pantalla.get_height() // 5

    indices_cuadricula: list[list[int]] = []

    for y in range(nfilas):
        for x in range(ncols):
            color: Color = (0, 30, 75)
            pygame.draw.rect(pantalla, color,[(x * tamano_bloque) + hueco_x, (y * tamano_bloque + hueco_y), tamano_bloque, tamano_bloque], 1)
            indices_cuadricula.append([(x * tamano_bloque) + hueco_x, (y * tamano_bloque + hueco_y), 0])

    return indices_cuadricula, ncols, nfilas, hueco_x, hueco_y

def comprobar_bloque(bloque_actual: Bloque, act_x: int, act_y: int) -> tuple[bool, bool]:
    bloque_valido: bool = True
    devolver_bloque: bool = False
    for y in range(3):
        for x in range(3):
            if y * 3 + x in bloque_actual.forma():
                if not (hueco_x <= x * bloque_actual.tamano + act_x <= (ncols - 1) * tamano_cuadricula + hueco_x):
                    devolver_bloque = True
                    bloque_valido = False
                elif not (hueco_y <= y * bloque_actual.tamano + act_y <= (nfilas - 1) * tamano_cuadricula + hueco_y):
                    devolver_bloque = True
                    bloque_valido = False
                elif x * bloque_actual.tamano + bloque_actual.x > ncols * tamano_cuadricula + hueco_x \
                        or x * bloque_actual.tamano + bloque_actual.x < hueco_x \
                        or y * bloque_actual.tamano + bloque_actual.y > nfilas * tamano_cuadricula + hueco_y \
                        or y * bloque_actual.tamano + bloque_actual.y < hueco_y:
                    bloque_valido = False

                if not bloque_valido:
                    break

                valor_x: int = ((act_x - hueco_x + x * tamano_cuadricula) // tamano_cuadricula)
                valor_y: int = ((act_y - hueco_y + y * tamano_cuadricula) // tamano_cuadricula)

                if (valor_y > nfilas - 1) or (valor_x > ncols - 1):
                    bloque_valido = False
                elif bloques_colocados[valor_y][valor_x] != None:
                    bloque_valido = False
    return devolver_bloque, bloque_valido

def comprobar_bloque_cabe(nuevo_bloque: Bloque) -> bool:
    hay_hueco: bool = False
    for fila in range(len(bloques_colocados)):
        for col_bloque in range(len(bloques_colocados[fila])):
            if bloques_colocados[fila][col_bloque] == None:
                cabe_iter: bool = True
                for bf in range(3):
                    for bc in range(3):
                        if bf * 3 + bc in nuevo_bloque.forma():
                            if (fila + bf < len(bloques_colocados)) and (col_bloque + bc < len(bloques_colocados[fila])):
                                if bloques_colocados[fila + bf][col_bloque + bc] != None:
                                    cabe_iter = False
                            else: cabe_iter = False
                if cabe_iter:
                    hay_hueco = True
                    break
    return hay_hueco

def comprobar_mensaje(mensaje_limpieza: list[str], mensajes_pantalla: list[list]) -> tuple[list[str], list[list]]:
    if len(mensaje_limpieza) > 0:
        fuente_mensaje: pygame.font.Font = pygame.font.Font('freesansbold.ttf', hueco_y // 5)

        for elemento in mensaje_limpieza:
            mensaje: pygame.Surface = fuente_mensaje.render(elemento, True, (255, 255, 255))
            rect_mensaje: pygame.Rect = mensaje.get_rect()
            rect_mensaje.center = (pantalla.get_width() // 2, (nfilas // 2) * tamano_cuadricula + hueco_y)

            if "FIN DEL JUEGO" not in mensaje_limpieza:
                if elemento == "¡Fila completada!":
                    rect_mensaje.y -= 15
                if elemento == "¡Columna completada!":
                    rect_mensaje.y += 15

            mensajes_pantalla.append([[mensaje, rect_mensaje], contador])
    return [], mensajes_pantalla

pantalla: pygame.Surface = pygame.display.set_mode((78 * 4, 160 * 4), 0, 32)
pygame.display.set_caption("Block Blast!")

tamano_cuadricula: int = 30

mover: bool = False
anadido: bool = False
juego_terminado: bool = False
partida_perdida: bool = False
contador_final: int = 0  # se inicializa para evitar "variable indefinida"

bloques_pantalla: list[Optional[Bloque]] = []
bloques_clicados: list[Bloque] = []
comprobacion_pantalla: list[Optional[bool]] = [False, False, False]

indices_cuadricula, ncols, nfilas, hueco_x, hueco_y = dibujar_cuadricula(tamano_cuadricula)

bloques_colocados: list[list[CasillaColocada]] = []
cuadricula_vacia: list[list[int]] = []
for y in range(nfilas):
    bloques_colocados.append([])
    cuadricula_vacia.append([])
    for x in range(ncols):
        bloques_colocados[-1].append(None)
        cuadricula_vacia[-1].append(0)

fuente_titulo: pygame.font.Font = pygame.font.Font('freesansbold.ttf', hueco_y // 3)
titulo: pygame.Surface = fuente_titulo.render('Block Blast!', True, (255, 255, 255))
rect_titulo: pygame.Rect = titulo.get_rect()
rect_titulo.center = (pantalla.get_width() // 2, hueco_y // 2)

puntuaciones: list[int] = []

archivo = open("puntuacion_maxima", 'a')
archivo.close()

archivo = open("puntuacion_maxima", 'r')
linea: str = archivo.readline()
while linea:
    linea = linea.strip()
    puntuaciones.append(int(linea))
    linea = archivo.readline()
archivo.close()

record: int
if len(puntuaciones) > 0:
    record = max(puntuaciones)
else:
    record = 0

fuente_record: pygame.font.Font = pygame.font.Font('freesansbold.ttf', hueco_y // 7)
texto_record: pygame.Surface = fuente_record.render("Récord: " + str(record), True, (255, 255, 255))
rect_record: pygame.Rect = texto_record.get_rect()
rect_record.center = (pantalla.get_width() // 3, hueco_y // 7)

puntuacion: int = 0
fuente_puntuacion: pygame.font.Font = pygame.font.Font('freesansbold.ttf', hueco_y // 6)
texto_puntuacion: pygame.Surface = fuente_puntuacion.render("Puntos: " + str(puntuacion), True, (255, 255, 255))
rect_puntuacion: pygame.Rect = texto_puntuacion.get_rect()
rect_puntuacion.center = (pantalla.get_width() // 2, hueco_y // 2 + hueco_y // 4)

mensaje_limpieza: list[str] = []
mensajes_pantalla: list[list] = []

x, y = 0, 0  # posición del ratón, se inicializa para evitar "variable indefinida"

contador: int = 0
while not juego_terminado:
    contador += 1

    pantalla.fill((0, 0, 0))
    dibujar_cuadricula(tamano_cuadricula)
    pantalla.blit(titulo, rect_titulo)
    pantalla.blit(fuente_puntuacion.render("Puntos: " + str(puntuacion), True, (255, 255, 255)), rect_puntuacion)
    pantalla.blit(fuente_record.render("Récord: " + str(record), True, (255, 255, 255)), rect_record)

    for bloque in bloques_pantalla:
        if bloque != None:
            dibujar_bloque(bloque)

    mensaje_limpieza, mensajes_pantalla = comprobar_mensaje(mensaje_limpieza, mensajes_pantalla)

    todos_colocados: bool = True
    for bloque in bloques_pantalla:
        if bloque:
            todos_colocados = False

    if todos_colocados and len(bloques_clicados) == 0:
        bloques_pantalla = []
        for espacio in range(3):
            tamano_bloque: int = tamano_cuadricula * 3
            margen: int = (pantalla.get_width() - tamano_bloque * 3) // 4
            bloque = Bloque(margen * (espacio + 1) + tamano_bloque * espacio, ((pantalla.get_height() - ((nfilas * tamano_cuadricula) + hueco_y)) // 2)+ ((nfilas * tamano_cuadricula) + hueco_y) - tamano_cuadricula * 3 // 2)

            bloques_pantalla.append(bloque)

    if (todos_colocados and len(bloques_clicados) == 0) or (todos_colocados == False and anadido):
        for i in range(len(bloques_pantalla)):
            bloque_i: Optional[Bloque] = bloques_pantalla[i]
            if bloque_i != None:
                comprobado: bool = comprobar_bloque_cabe(bloque_i)
                comprobacion_pantalla[i] = comprobado
            else:
                comprobacion_pantalla[i] = None
        hay_alguno: bool = False
        for elemento in comprobacion_pantalla:
            if elemento == True:
                hay_alguno = True
        if hay_alguno:
            for bloque in bloques_pantalla:
                if bloque != None:
                    dibujar_bloque(bloque)
        else:
            mensaje_limpieza.append("FIN DEL JUEGO")
            partida_perdida = True
            contador_final = contador

    if anadido:
        bloques_a_limpiar: list[list[int]] = []
        columnas: list[list[int]] = []
        for y in range(nfilas):
            bloques_a_limpiar.append([])
            columnas.append([])
            for x in range(ncols):
                bloques_a_limpiar[-1].append(0)
                columnas[y].append(0)

        for fila in range(len(bloques_colocados)):
            fila_completa: bool = True
            for casilla in bloques_colocados[fila]:
                if casilla == None:
                    fila_completa = False

            if fila_completa:
                bloques_a_limpiar[fila] = []
                for casilla in bloques_colocados[fila]:
                    bloques_a_limpiar[fila].append(1)
                mensaje_limpieza.append("¡Fila completada!")

        for col in range(len(columnas)):
            for fila in range(len(bloques_colocados)):
                if bloques_colocados[fila][col] == None:
                    columnas[col][fila] = 0
                else:
                    columnas[col][fila] = 1

            col_completa: bool = True
            for valor in columnas[col]:
                if valor == 0:
                    col_completa = False

            if col_completa:
                for fila in range(len(bloques_a_limpiar)):
                    bloques_a_limpiar[fila][col] = 1
                mensaje_limpieza.append("¡Columna completada!")

        contador_limpiados: int = 0
        for y in range(nfilas):
            for x in range(ncols):
                if bloques_a_limpiar[y][x] == 1:
                    bloques_colocados[y][x] = None
                    contador_limpiados += 1

        puntuacion += contador_limpiados * 2
        anadido = False

    for fila in range(len(bloques_colocados)):
        for col in range(len(bloques_colocados[fila])):
            info_bloque: CasillaColocada = bloques_colocados[fila][col]
            if info_bloque != None:
                pygame.draw.rect(pantalla, info_bloque[1],[(col * tamano_cuadricula) + hueco_x, (fila * tamano_cuadricula + hueco_y), tamano_cuadricula, tamano_cuadricula])

    for mensaje in mensajes_pantalla:
        if (contador - mensaje[1]) < 1000:
            pantalla.blit(mensaje[0][0], mensaje[0][1])
        else:
            mensajes_pantalla.remove(mensaje)

    if not(partida_perdida):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                juego_terminado = True
                continue

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if mover:
                    bloque_actual: Bloque = bloques_clicados[0]

                    devolver_bloque: bool = False
                    dif_x: int = 100000000
                    dif_y: int = 100000000
                    act_x: int = 0
                    act_y: int = 0
                    for punto in indices_cuadricula:
                        if abs(bloque_actual.x - punto[0]) < dif_x:
                            dif_x = abs(bloque_actual.x - punto[0])
                            act_x  = punto[0]
                        if abs(bloque_actual.y - punto[1]) < dif_y:
                            dif_y = abs(bloque_actual.y - punto[1])
                            act_y = punto[1]

                    devolver_bloque, bloque_valido = comprobar_bloque(bloque_actual, act_x, act_y)

                    if devolver_bloque:
                        lugar: int = bloques_pantalla.index(None)

                        tamano_bloque = bloque_actual.tamano * 3
                        margen = (pantalla.get_width() - tamano_bloque * 3) // 4

                        bloque_actual.x = margen * (lugar + 1) + (bloque_actual.tamano * 3) * lugar
                        bloque_actual.y = ((pantalla.get_height() - ((nfilas * tamano_cuadricula) + hueco_y)) // 2) + ((nfilas * tamano_cuadricula) + hueco_y) - tamano_cuadricula * 3 // 2
                        bloques_pantalla[lugar] = bloque_actual
                        bloques_clicados.remove(bloque_actual)
                        mover = False
                        break

                    if bloque_valido:
                        bloque_actual.x, bloque_actual.y = act_x, act_y

                        contador_bloques: int = 0

                        for y in range(3):
                            for x in range(3):
                                if y * 3 + x in bloque_actual.forma():
                                    valor_x: int = ((act_x - hueco_x + x * tamano_cuadricula) // tamano_cuadricula)
                                    valor_y: int = ((act_y - hueco_y + y * tamano_cuadricula) // tamano_cuadricula)

                                    contador_bloques += 1

                                    bloques_colocados[valor_y][valor_x] = (True, bloque_actual.color)

                        puntuacion += contador_bloques

                        anadido = True
                        bloques_clicados.remove(bloque_actual)
                        mover = False
                    else:
                        x, y = evento.pos
                        bloque_actual.x, bloque_actual.y = x, y
                else:
                    x, y = evento.pos
                    for bloque in bloques_pantalla:
                        if bloque != None and (bloque.x <= x <= bloque.x + bloque.tamano * 3 and bloque.y <= y <= bloque.y + bloque.tamano * 3):
                            bloques_clicados.append(bloque)
                            bloques_pantalla[bloques_pantalla.index(bloque)] = None
                            mover = True

            if evento.type == pygame.MOUSEMOTION:
                x, y = evento.pos

    if mover:
        for bloque in bloques_clicados:
            bloque.x = x - bloque.tamano
            bloque.y = y - (bloque.tamano * 3) // 2

            dibujar_bloque(bloque)

    pygame.display.update()

    if partida_perdida:
        if contador - contador_final > 4000:
            juego_terminado = True

archivo = open("puntuacion_maxima", 'a')
archivo.write(str(puntuacion) + "\n")
archivo.close()

pygame.quit()
