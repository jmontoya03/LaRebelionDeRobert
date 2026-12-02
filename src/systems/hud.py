import pygame
import math


class HUDSystem:

    def __init__(self):

        # Colores de la interfaz
        self.dorado = (205, 173, 111)
        self.blanco = (238, 230, 214)
        self.gris = (150, 150, 150)
        self.verde = (145, 190, 145)

        # Tipografias
        self.fuente_titulo = pygame.font.SysFont(
            "Georgia", 13, bold=True
        )

        self.fuente_objetivo = pygame.font.SysFont(
            "Georgia", 17
        )

        self.fuente_ayuda = pygame.font.SysFont(
            "Georgia", 14
        )

    # =====================================
    # CREAR PANEL TRANSPARENTE
    # =====================================

    def crear_panel(self, ancho, alto):

        panel = pygame.Surface(
            (ancho, alto),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            panel,
            (15, 17, 23, 218),
            panel.get_rect(),
            border_radius=6
        )

        pygame.draw.rect(
            panel,
            (185, 150, 87, 210),
            panel.get_rect(),
            width=1,
            border_radius=6
        )

        return panel

    # =====================================
    # OBJETIVO PRINCIPAL
    # =====================================

    def dibujar_objetivo(
        self, pantalla, zona, objetivo, ayuda=""
    ):

        ancho = 340
        alto = 100 if ayuda else 72

        panel = self.crear_panel(ancho, alto)

        titulo = self.fuente_titulo.render(
            zona.upper(),
            True,
            self.dorado
        )

        panel.blit(titulo, (15, 10))

        pygame.draw.line(
            panel,
            (100, 85, 60),
            (15, 31),
            (ancho - 15, 31)
        )

        pygame.draw.polygon(
            panel,
            self.dorado,
            [
                (20, 42),
                (25, 48),
                (20, 54),
                (15, 48)
            ]
        )

        texto = self.fuente_objetivo.render(
            objetivo,
            True,
            self.blanco
        )

        panel.blit(texto, (34, 38))

        if ayuda:

            texto_ayuda = self.fuente_ayuda.render(
                ayuda,
                True,
                self.gris
            )

            panel.blit(texto_ayuda, (34, 68))

        pantalla.blit(panel, (16, 16))

    # =====================================
    # OBJETIVOS SECUNDARIOS
    # =====================================

    def dibujar_lista(
        self, pantalla, titulo, objetivos, paso
    ):

        ancho = 340
        alto = 82 + len(objetivos) * 27

        panel = self.crear_panel(ancho, alto)

        texto_titulo = self.fuente_titulo.render(
            titulo.upper(),
            True,
            self.dorado
        )

        panel.blit(texto_titulo, (15, 10))

        pygame.draw.line(
            panel,
            (100, 85, 60),
            (15, 31),
            (ancho - 15, 31)
        )

        for indice, objetivo in enumerate(objetivos):

            y = 44 + indice * 27

            if indice < paso:

                color = self.verde

                pygame.draw.lines(
                    panel,
                    color,
                    False,
                    [
                        (15, y + 6),
                        (19, y + 10),
                        (26, y + 1)
                    ],
                    2
                )

            elif indice == paso:

                color = self.dorado

                pygame.draw.polygon(
                    panel,
                    color,
                    [
                        (20, y),
                        (26, y + 6),
                        (20, y + 12),
                        (14, y + 6)
                    ]
                )

            else:

                color = self.gris

                pygame.draw.circle(
                    panel,
                    color,
                    (20, y + 6),
                    4,
                    1
                )

            texto = self.fuente_objetivo.render(
                objetivo,
                True,
                color
            )

            panel.blit(texto, (34, y - 3))

        # Progreso de objetivos
        total = len(objetivos)

        progreso = min(paso, total) / max(1, total)

        y_barra = alto - 14

        pygame.draw.rect(
            panel,
            (65, 58, 48),
            (15, y_barra, ancho - 30, 4)
        )

        pygame.draw.rect(
            panel,
            self.dorado,
            (
                15,
                y_barra,
                int((ancho - 30) * progreso),
                4
            )
        )

        texto_progreso = self.fuente_ayuda.render(
            f"Progreso: {min(paso, total)} de {total}",
            True,
            self.gris
        )

        panel.blit(
            texto_progreso,
            (15, alto - 35)
        )

        pantalla.blit(panel, (16, 16))

    # =====================================
    # MARCADOR SOBRE UN PERSONAJE
    # =====================================

    def dibujar_marcador(
        self, pantalla, x, y
    ):

        x = int(x)

        # Movimiento vertical suave
        tiempo = pygame.time.get_ticks() / 1000

        y = int(
            y + math.sin(tiempo * 3) * 3
        )

        puntos = [
            (x, y - 8),
            (x + 7, y),
            (x, y + 8),
            (x - 7, y)
        ]

        pygame.draw.polygon(
            pantalla,
            self.dorado,
            puntos
        )

        pygame.draw.polygon(
            pantalla,
            (65, 48, 25),
            puntos,
            1
        )

    # =====================================
    # INDICADOR CONTEXTUAL
    # =====================================

    def dibujar_interaccion(
        self, pantalla, x, y, accion="Hablar"
    ):

        texto = self.fuente_ayuda.render(
            accion,
            True,
            self.blanco
        )

        ancho = texto.get_width() + 54

        panel = self.crear_panel(ancho, 30)

        pygame.draw.rect(
            panel,
            self.dorado,
            (8, 5, 20, 20),
            width=1,
            border_radius=3
        )

        tecla = self.fuente_ayuda.render(
            "E",
            True,
            self.dorado
        )

        panel.blit(
            tecla,
            tecla.get_rect(center=(18, 15))
        )

        panel.blit(texto, (36, 6))

        posicion_x = max(
            5,
            min(
                int(x - ancho // 2),
                pantalla.get_width() - ancho - 5
            )
        )

        pantalla.blit(
            panel,
            (posicion_x, int(y))
        )