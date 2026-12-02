import pygame


class TutorialSystem:

    def __init__(self):

        self.activo = False
        self.titulo = ""
        self.subtitulo = ""
        self.controles = []
        self.descripcion = ""

        self.fuente_titulo = pygame.font.SysFont(
            "Georgia", 32, bold=True
        )

        self.fuente_texto = pygame.font.SysFont(
            "Arial", 22
        )

        self.fuente_teclas = pygame.font.SysFont(
            "Arial", 22, bold=True
        )

        self.fuente_ayuda = pygame.font.SysFont(
            "Arial", 18
        )

        self.dorado = (220, 185, 120)
        self.blanco = (235, 230, 220)

    def mostrar(
        self,
        titulo,
        subtitulo,
        controles,
        descripcion=""
    ):

        self.titulo = titulo
        self.subtitulo = subtitulo
        self.controles = controles
        self.descripcion = descripcion
        self.activo = True

    def cerrar(self):
        self.activo = False

    def dibujar(self, pantalla):

        if not self.activo:
            return

        ancho = pantalla.get_width()
        alto = pantalla.get_height()

        # Oscurecer el escenario
        sombra = pygame.Surface(
            (ancho, alto),
            pygame.SRCALPHA
        )

        sombra.fill((0, 0, 0, 175))
        pantalla.blit(sombra, (0, 0))

        # Panel central
        panel = pygame.Rect(
            0, 0, 650, 430
        )

        panel.center = (
            ancho // 2,
            alto // 2
        )

        pygame.draw.rect(
            pantalla,
            (25, 28, 34),
            panel,
            border_radius=8
        )

        pygame.draw.rect(
            pantalla,
            self.dorado,
            panel,
            2,
            border_radius=8
        )

        # Titulo
        titulo = self.fuente_titulo.render(
            self.titulo,
            True,
            self.dorado
        )

        pantalla.blit(
            titulo,
            titulo.get_rect(
                midtop=(panel.centerx, panel.y + 20)
            )
        )

        # Subtitulo
        subtitulo = self.fuente_texto.render(
            self.subtitulo,
            True,
            self.blanco
        )

        pantalla.blit(
            subtitulo,
            subtitulo.get_rect(
                midtop=(panel.centerx, panel.y + 65)
            )
        )

        # Separador superior
        pygame.draw.line(
            pantalla,
            self.dorado,
            (panel.x + 35, panel.y + 100),
            (panel.right - 35, panel.y + 100),
            1
        )

        # Dibujar las instrucciones
        y = panel.y + 120

        for tecla, accion in self.controles:

            texto_tecla = self.fuente_teclas.render(
                tecla,
                True,
                self.dorado
            )

            texto_accion = self.fuente_texto.render(
                accion,
                True,
                self.blanco
            )

            pantalla.blit(
                texto_tecla,
                (panel.x + 40, y)
            )

            pantalla.blit(
                texto_accion,
                (panel.x + 290, y)
            )

            y += 35

        # Descripcion adicional
        descripcion = self.fuente_ayuda.render(
            self.descripcion,
            True,
            self.blanco
        )

        pantalla.blit(
            descripcion,
            descripcion.get_rect(
                center=(panel.centerx, panel.bottom - 75)
            )
        )

        # Separador inferior
        pygame.draw.line(
            pantalla,
            self.dorado,
            (panel.x + 35, panel.bottom - 55),
            (panel.right - 35, panel.bottom - 55),
            1
        )

        # Indicacion para comenzar
        continuar = self.fuente_texto.render(
            "ENTER - Comenzar",
            True,
            self.dorado
        )

        pantalla.blit(
            continuar,
            continuar.get_rect(
                center=(panel.centerx, panel.bottom - 28)
            )
        )