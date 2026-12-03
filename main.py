import importlib
import sys

try:
    pygame = importlib.import_module("pygame")
except ModuleNotFoundError as error:
    raise SystemExit(
        "No se encontró pygame. Instálalo con: python -m pip install pygame"
    ) from error

pygame.init()

# -------------------------
# CONFIGURACIÓN
# -------------------------

ANCHO = 1100
ALTO = 700

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("PixelArt Studio")

# Colores
FONDO = (25, 27, 35)
BLANCO = (255, 255, 255)
GRIS = (70, 70, 80)
MORADO = (120, 70, 200)

# Tamaño del Pixel Art
COLUMNAS = 32
FILAS = 32

# Tamaño visual de cada píxel
TAM_PIXEL = 15

# Posición del lienzo
CANVAS_X = 300
CANVAS_Y = 100

# Color seleccionado
color_actual = (255, 0, 0)

# Matriz de píxeles
pixels = []

for y in range(FILAS):
    fila = []

    for x in range(COLUMNAS):
        fila.append((255, 255, 255))

    pixels.append(fila)


# -------------------------
# DIBUJAR LIENZO
# -------------------------

def dibujar_lienzo():

    for y in range(FILAS):

        for x in range(COLUMNAS):

            color = pixels[y][x]

            rect = pygame.Rect(
                CANVAS_X + x * TAM_PIXEL,
                CANVAS_Y + y * TAM_PIXEL,
                TAM_PIXEL,
                TAM_PIXEL
            )

            pygame.draw.rect(
                pantalla,
                color,
                rect
            )

            pygame.draw.rect(
                pantalla,
                GRIS,
                rect,
                1
            )


# -------------------------
# PROGRAMA PRINCIPAL
# -------------------------

reloj = pygame.time.Clock()

while True:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # CLICK DEL MOUSE
        if evento.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            # Comprobar si está dentro del lienzo
            if (
                CANVAS_X <= mouse_x < CANVAS_X + COLUMNAS * TAM_PIXEL
                and
                CANVAS_Y <= mouse_y < CANVAS_Y + FILAS * TAM_PIXEL
            ):

                columna = (mouse_x - CANVAS_X) // TAM_PIXEL
                fila = (mouse_y - CANVAS_Y) // TAM_PIXEL

                pixels[fila][columna] = color_actual

    # Fondo
    pantalla.fill(FONDO)

    # Dibujar lienzo
    dibujar_lienzo()

    pygame.display.flip()

    reloj.tick(60)