import pygame


class Player:

    def __init__(self, x, y, ancho, alto):

        # Posición y dimensiones
        self.rect = pygame.Rect(x, y, ancho, alto)

        # Movimiento y física
        self.velocidad = 220
        self.velocidad_salto = -600
        self.velocidad_y = 0
        self.gravedad = 1500

        # Estados del personaje
        self.en_suelo = False
        self.caminando = False
        self.mirando_derecha = True

    def saltar(self):

        if self.en_suelo:
            self.velocidad_y = self.velocidad_salto
            self.en_suelo = False

    def actualizar(self, dt, teclas, suelo, ancho_mundo, bloqueado=False):

        self.caminando = False

        # Movimiento horizontal
        if not bloqueado:

            if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
                self.rect.x -= int(self.velocidad * dt)
                self.mirando_derecha = False
                self.caminando = True

            elif teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
                self.rect.x += int(self.velocidad * dt)
                self.mirando_derecha = True
                self.caminando = True

        # Límites del escenario
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(ancho_mundo, self.rect.right)

        # Gravedad
        self.velocidad_y += self.gravedad * dt
        self.rect.y += int(self.velocidad_y * dt)

        # Colisión con el suelo
        if (
            self.rect.bottom >= suelo.top
            and self.rect.right > suelo.left
            and self.rect.left < suelo.right
            and self.velocidad_y >= 0
        ):
            self.rect.bottom = suelo.top
            self.velocidad_y = 0
            self.en_suelo = True

        else:
            self.en_suelo = False

    def reiniciar(self):

        self.rect.topleft = (100, 310)
        self.velocidad_y = 0
        self.en_suelo = True
        self.caminando = False
        self.mirando_derecha = True
