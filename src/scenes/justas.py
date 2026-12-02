import pygame


class JustasScene:

    def __init__(self, ancho, alto):

        self.ancho = ancho
        self.alto = alto

        self.suelo_colision = pygame.Rect(
            0, 450, ancho, 90
        )

        # Personajes y puntos de interés
        self.heraldo = pygame.Rect(220, 370, 45, 80)
        self.tribuna = pygame.Rect(760, 350, 100, 100)

        # Estado narrativo
        self.torneo_presenciado = False
        self.coronacion_presenciada = False

        self.fuente = pygame.font.SysFont(
            "Georgia", 28, bold=True
        )

        self.fuente_pequena = pygame.font.SysFont(
            "Arial", 21
        )

    def reiniciar(self):

        self.torneo_presenciado = False
        self.coronacion_presenciada = False

    def dibujar(self, pantalla):

        # Cielo
        pantalla.fill((105, 130, 155))

        # Murallas de Harrenhal
        pygame.draw.rect(
            pantalla,
            (60, 65, 70),
            (0, 150, self.ancho, 300)
        )

        # Torres
        for x in (40, 310, 620, 900):
            pygame.draw.rect(
                pantalla,
                (48, 52, 58),
                (x, 65, 80, 385)
            )

        # Arena de las justas
        pygame.draw.rect(
            pantalla,
            (139, 112, 78),
            (0, 405, self.ancho, 135)
        )

        # Barrera central
        pygame.draw.rect(
            pantalla,
            (110, 70, 43),
            (80, 410, self.ancho - 160, 14)
        )

        # Heraldo
        pygame.draw.rect(
            pantalla,
            (155, 125, 55),
            self.heraldo
        )

        # Tribuna
        pygame.draw.rect(
            pantalla,
            (93, 57, 47),
            self.tribuna
        )

        # Etiquetas
        nombre = self.fuente_pequena.render(
            "Heraldo",
            True,
            (255, 255, 255)
        )

        pantalla.blit(
            nombre,
            (self.heraldo.x - 14, self.heraldo.y - 30)
        )

        nombre_tribuna = self.fuente_pequena.render(
            "Tribuna principal",
            True,
            (255, 255, 255)
        )

        pantalla.blit(
            nombre_tribuna,
            (self.tribuna.x - 25, self.tribuna.y - 35)
        )

        titulo = self.fuente.render(
            "TORNEO DE HARRENHAL",
            True,
            (240, 215, 160)
        )

        pantalla.blit(
            titulo,
            ((self.ancho - titulo.get_width()) // 2, 25)
        )

        ayuda = self.fuente_pequena.render(
            "ESC - Regresar al banquete",
            True,
            (255, 255, 255)
        )

        pantalla.blit(
            ayuda,
            (20, self.alto - 35)
        )
