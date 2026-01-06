import pygame
pygame.init()

ANCHO = 1380
ALTO = 780

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Tron")
reloj = pygame.time.Clock()

celda = 20
mapa = [[0 for y in range(ALTO // celda)] for x in range(ANCHO // celda)]  # mapa
jugador = [ANCHO // (celda * 3), ALTO // (celda * 2), "derecha"]  # jugador
jugador2 = [int(ANCHO // (celda * 1.5)), ALTO // (celda * 2), "izquierda"]  # jugador 2

# COLORES
FONDO = (30, 30, 30)
JUGADOR1_COLOR = (0, 255, 255)
JUGADOR2_COLOR = (255, 150, 0)
JUGADOR1_CABEZA = (0, 100, 255)
JUGADOR2_CABEZA = (255, 50, 0)
NEGRO = (0, 0, 0)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # CONTROL JUGADOR 1 (WASD)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_d] and jugador[2] != "izquierda":
        jugador[2] = "derecha"
    elif keys[pygame.K_a] and jugador[2] != "derecha":
        jugador[2] = "izquierda"
    elif keys[pygame.K_w] and jugador[2] != "abajo":
        jugador[2] = "arriba"
    elif keys[pygame.K_s] and jugador[2] != "arriba":
        jugador[2] = "abajo"

    # CONTROL JUGADOR 2 (FLECHAS)
    if keys[pygame.K_RIGHT] and jugador2[2] != "izquierda":
        jugador2[2] = "derecha"
    elif keys[pygame.K_LEFT] and jugador2[2] != "derecha":
        jugador2[2] = "izquierda"
    elif keys[pygame.K_UP] and jugador2[2] != "abajo":
        jugador2[2] = "arriba"
    elif keys[pygame.K_DOWN] and jugador2[2] != "arriba":
        jugador2[2] = "abajo"

    # LÓGICA DE MOVIMIENTO
    if jugador[2] == "derecha":
        jugador[0] += 1
    elif jugador[2] == "izquierda":
        jugador[0] -= 1
    elif jugador[2] == "arriba":
        jugador[1] -= 1
    elif jugador[2] == "abajo":
        jugador[1] += 1

    if jugador2[2] == "derecha":
        jugador2[0] += 1
    elif jugador2[2] == "izquierda":
        jugador2[0] -= 1
    elif jugador2[2] == "arriba":
        jugador2[1] -= 1
    elif jugador2[2] == "abajo":
        jugador2[1] += 1

    # DETECCIÓN DE COLISIONES
    jugador_x = jugador[0] % len(mapa)
    jugador_y = jugador[1] % len(mapa[0])
    jugador2_x = jugador2[0] % len(mapa)
    jugador2_y = jugador2[1] % len(mapa[0])

    # Verificar colisiones para jugador 1
    if (mapa[jugador_x][jugador_y] != 0 or  # Choca con rastro
        jugador[0] < 0 or jugador[0] >= len(mapa) or  # Fuera de límites X
        jugador[1] < 0 or jugador[1] >= len(mapa[0])):  # Fuera de límites Y
        
        # Reiniciar juego
        mapa = [[0 for y in range(ALTO // celda)] for x in range(ANCHO // celda)]
        jugador = [ANCHO // (celda * 3), ALTO // (celda * 2), "derecha"]
        jugador2 = [int(ANCHO // (celda * 1.5)), ALTO // (celda * 2), "izquierda"]
        continue  # Saltar al siguiente frame para evitar errores

    # Verificar colisiones para jugador 2
    if (mapa[jugador2_x][jugador2_y] != 0 or
        jugador2[0] < 0 or jugador2[0] >= len(mapa) or
        jugador2[1] < 0 or jugador2[1] >= len(mapa[0])):
        
        # Reiniciar juego
        mapa = [[0 for y in range(ALTO // celda)] for x in range(ANCHO // celda)]
        jugador = [ANCHO // (celda * 3), ALTO // (celda * 2), "derecha"]
        jugador2 = [int(ANCHO // (celda * 1.5)), ALTO // (celda * 2), "izquierda"]
        continue

    # DEJAR RASTRO
    mapa[jugador_x][jugador_y] = 1  # Rastro del jugador 1
    mapa[jugador2_x][jugador2_y] = 2  # Rastro del jugador 2

    # GRÁFICOS
    ventana.fill(FONDO)  # color de fondo
    
    # Dibujar rastros
    for x in range(len(mapa)):
        for y in range(len(mapa[0])):
            if mapa[x][y] == 1:
                pygame.draw.rect(ventana, JUGADOR1_COLOR, 
                                (x * celda, y * celda, celda, celda))
            elif mapa[x][y] == 2:  # ¡ERA UN 'if' DEBERÍA SER 'elif'!
                pygame.draw.rect(ventana, JUGADOR2_COLOR, 
                                (x * celda, y * celda, celda, celda))

    # Dibujar cabezas de los jugadores
    # Jugador 1 
    pygame.draw.rect(ventana, JUGADOR1_CABEZA, 
                    ((jugador[0] - 1) * celda, (jugador[1] - 1) * celda, 
                     celda * 3, celda * 3))
    # Centro de la cabeza jugador 1
    pygame.draw.rect(ventana, NEGRO, 
                    (jugador[0] * celda, jugador[1] * celda, celda, celda))

    # Jugador 2 
    pygame.draw.rect(ventana, JUGADOR2_CABEZA, 
                    ((jugador2[0] - 1) * celda, (jugador2[1] - 1) * celda, 
                     celda * 3, celda * 3))
    # Centro de la cabeza jugador 2
    pygame.draw.rect(ventana, NEGRO, 
                    (jugador2[0] * celda, jugador2[1] * celda, celda, celda))

    pygame.display.flip()  # actualizar pantalla
    reloj.tick(15)  # fps