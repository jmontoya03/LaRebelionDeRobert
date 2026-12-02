import pygame

from src.scenes.rebelion import RebelionScene
from src.scenes.nido_aguilas import NidoAguilasScene
from src.scenes.batalla import BatallaScene


class Capitulo2Scene:
    """
    Orquestador del capítulo 2.
    Mantiene la interfaz esperada por main.py:
    reiniciar, manejar_evento, actualizar, dibujar y solicita_salir.
    """

    TUTORIALES = {
        "cinematica": {
            "titulo": "CONTROLES · SECUENCIAS NARRATIVAS",
            "subtitulo": "Sigue la historia y avanza cuando quieras.",
            "lineas": [
                "ENTER / ESPACIO: avanzar al siguiente fotograma o diálogo.",
                "Las secuencias automáticas también pueden avanzarse antes.",
                "F1 / H: consultar la ayuda contextual durante el capítulo.",
                "P: pausar. ESC: volver al menú principal.",
            ],
        },
        "exploracion": {
            "titulo": "CONTROLES · NIDO DE ÁGUILAS",
            "subtitulo": "Explora el salón como Eddard Stark.",
            "lineas": [
                "A / D o FLECHAS: caminar a izquierda y derecha.",
                "Acércate a Jon Arryn o Robert y pulsa E para hablar.",
                "ENTER / ESPACIO: avanzar los diálogos.",
                "F1 / H: volver a consultar los controles.",
            ],
        },
        "puerto": {
            "titulo": "CONTROLES · COMBATE EN PUERTO GAVIOTA",
            "subtitulo": "Controla a Robert y derrota a los defensores.",
            "lineas": [
                "A / D o FLECHAS: moverse. ESPACIO: saltar.",
                "J: ataque normal. K: ataque fuerte.",
                "Mantén L para bloquear; reduce el daño frontal recibido.",
                "Vigila la barra de vida y elimina a los enemigos para avanzar.",
                "F1 / H: consultar esta ayuda durante el combate.",
            ],
        },
        "refugio": {
            "titulo": "CONTROLES · REFUGIO ESTIVAL",
            "subtitulo": "Sobrevive a las tres oleadas enemigas.",
            "lineas": [
                "Primera oleada: Casa Grandison.",
                "Segunda oleada: Casa Cafferen.",
                "Tercera oleada: Casa Fell.",
                "Los controles son los mismos que en Puerto Gaviota:",
                "A / D mover · ESPACIO saltar · J normal · K fuerte · L bloquear.",
                "Derrota cada oleada para que comience la siguiente.",
            ],
        },
    }

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.fuente = pygame.font.SysFont("Georgia", 25, bold=True)
        self.fuente_ayuda = pygame.font.SysFont("Arial", 16)
        self.fuente_tutorial_titulo = pygame.font.SysFont("Georgia", 25, bold=True)
        self.fuente_tutorial_subtitulo = pygame.font.SysFont("Arial", 18, bold=True)
        self.fuente_tutorial = pygame.font.SysFont("Arial", 17)
        self.fuente_tutorial_pie = pygame.font.SysFont("Arial", 14)

        self.rebelion = None
        self.nido = None
        self.batalla = None
        self.estado = "sin_iniciar"
        self.pausado = False
        self.mostrar_ayuda = False
        self.solicita_salir = False
        self.capitulo_completado = False

        self.tutoriales_vistos = set()
        self.tutorial_activo = False
        self.tutorial_actual = None

    def reiniciar(self):
        self.solicita_salir = False
        self.capitulo_completado = False
        self.pausado = False
        self.mostrar_ayuda = False
        self.nido = None
        self.batalla = None
        self.tutoriales_vistos.clear()
        self.tutorial_activo = False
        self.tutorial_actual = None

        self.rebelion = RebelionScene(self.ancho, self.alto)
        self.rebelion.iniciar("escena1")
        self.estado = "rebelion_1"
        self._activar_tutorial("cinematica")

    def _activar_tutorial(self, clave):
        """Muestra cada tutorial automático una sola vez por partida."""
        if clave in self.tutoriales_vistos:
            return
        if clave not in self.TUTORIALES:
            return
        self.tutoriales_vistos.add(clave)
        self.tutorial_actual = clave
        self.tutorial_activo = True
        self.mostrar_ayuda = False
        self.pausado = False

    def manejar_evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                self.solicita_salir = True
                return

            if self.tutorial_activo:
                if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self.tutorial_activo = False
                return

            if evento.key == pygame.K_p:
                self.pausado = not self.pausado
                if self.pausado:
                    self.mostrar_ayuda = False
                return

            if evento.key in (pygame.K_F1, pygame.K_h):
                self.mostrar_ayuda = not self.mostrar_ayuda
                return

            if self.pausado or self.mostrar_ayuda:
                return

        elif self.tutorial_activo or self.pausado or self.mostrar_ayuda:
            return

        if self.tutorial_activo or self.pausado or self.mostrar_ayuda:
            return

        if self.estado.startswith("rebelion_"):
            self.rebelion.manejar_evento(evento)
        elif self.estado == "nido":
            self.nido.manejar_evento(evento)
        elif self.estado in ("puerto", "refugio"):
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                self.batalla.saltar()
            self.batalla.manejar_evento(evento)
        elif self.estado == "completado" and evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.solicita_salir = True

    def actualizar(self, dt):
        if (
            self.pausado
            or self.mostrar_ayuda
            or self.tutorial_activo
            or self.solicita_salir
        ):
            return

        if self.estado.startswith("rebelion_"):
            self.rebelion.actualizar(dt)
            if self.rebelion.terminada:
                self._siguiente_rebelion()

        elif self.estado == "nido":
            self.nido.actualizar(dt)
            if self.nido.terminada:
                self.batalla = BatallaScene(self.ancho, self.alto, "puerto")
                self.estado = "puerto"
                self._activar_tutorial("puerto")

        elif self.estado in ("puerto", "refugio"):
            self.batalla.actualizar(dt)
            if self.batalla.terminada:
                if self.estado == "puerto":
                    self.rebelion.iniciar("escena6")
                    self.estado = "rebelion_6"
                else:
                    self.rebelion.iniciar("escena8")
                    self.estado = "rebelion_8"

        if self.estado in ("rebelion_6", "rebelion_8"):
            if self.rebelion.terminada:
                if self.estado == "rebelion_6":
                    self.batalla = BatallaScene(self.ancho, self.alto, "refugio")
                    self.estado = "refugio"
                    self._activar_tutorial("refugio")
                else:
                    self.estado = "completado"
                    self.capitulo_completado = True

    def _siguiente_rebelion(self):
        if self.estado == "rebelion_1":
            self.rebelion.iniciar("escena2")
            self.estado = "rebelion_2"
        elif self.estado == "rebelion_2":
            self.rebelion.iniciar("escena3")
            self.estado = "rebelion_3"
        elif self.estado == "rebelion_3":
            self.nido = NidoAguilasScene(self.ancho, self.alto)
            self.estado = "nido"
            self._activar_tutorial("exploracion")

    def _contexto_actual(self):
        if self.estado == "nido":
            return "exploracion"
        if self.estado == "puerto":
            return "puerto"
        if self.estado == "refugio":
            return "refugio"
        if self.estado.startswith("rebelion_"):
            return "cinematica"
        return "cinematica"

    def _texto_ayuda_actual(self):
        clave = self._contexto_actual()
        datos = self.TUTORIALES[clave]
        return "\n".join([datos["titulo"], *datos["lineas"], "P: pausar · ESC: menú"])

    def dibujar(self, pantalla):
        pantalla.fill((12, 14, 19))

        if self.estado.startswith("rebelion_"):
            self.rebelion.dibujar(pantalla)
        elif self.estado == "nido":
            self.nido.dibujar(pantalla)
        elif self.estado in ("puerto", "refugio"):
            self.batalla.dibujar(pantalla)
        elif self.estado == "completado":
            self._dibujar_final(pantalla)

        if self.tutorial_activo:
            self._dibujar_tutorial(pantalla)
        elif self.pausado:
            self._dibujar_overlay(pantalla, "PAUSA", "P · Continuar")
        elif self.mostrar_ayuda:
            self._dibujar_overlay(pantalla, "AYUDA CONTEXTUAL", self._texto_ayuda_actual())

    def _dibujar_tutorial(self, pantalla):
        datos = self.TUTORIALES[self.tutorial_actual]
        ancho_panel = min(self.ancho - 48, 780)
        ancho_texto = ancho_panel - 64

        lineas = []
        for texto in datos["lineas"]:
            lineas.extend(self._envolver(texto, self.fuente_tutorial, ancho_texto))

        alto_panel = 145 + len(lineas) * 27
        alto_panel = min(alto_panel, self.alto - 40)
        panel = pygame.Surface((ancho_panel, alto_panel), pygame.SRCALPHA)

        pygame.draw.rect(panel, (10, 13, 19, 245), panel.get_rect(), border_radius=12)
        pygame.draw.rect(panel, (190, 155, 91, 235), panel.get_rect(), 2, border_radius=12)

        titulo = self.fuente_tutorial_titulo.render(datos["titulo"], True, (220, 185, 120))
        panel.blit(titulo, ((ancho_panel - titulo.get_width()) // 2, 20))

        subtitulo = self.fuente_tutorial_subtitulo.render(
            datos["subtitulo"], True, (240, 235, 225)
        )
        panel.blit(subtitulo, ((ancho_panel - subtitulo.get_width()) // 2, 61))

        y = 103
        for linea in lineas:
            render = self.fuente_tutorial.render(linea, True, (235, 232, 224))
            panel.blit(render, (32, y))
            y += 27

        pie = self.fuente_tutorial_pie.render(
            "ENTER / ESPACIO · Entendido", True, (220, 185, 120)
        )
        panel.blit(pie, (ancho_panel - pie.get_width() - 24, alto_panel - 28))

        pantalla.blit(
            panel,
            ((self.ancho - ancho_panel) // 2, (self.alto - alto_panel) // 2),
        )

    def _dibujar_final(self, pantalla):
        pantalla.fill((16, 19, 24))
        titulo = self.fuente.render("CAPÍTULO II COMPLETADO", True, (220, 185, 120))
        pantalla.blit(titulo, ((self.ancho - titulo.get_width()) // 2, 175))
        subtitulo = pygame.font.SysFont("Georgia", 21).render(
            "EL COMIENZO DE LA REBELIÓN", True, (240, 235, 225)
        )
        pantalla.blit(subtitulo, ((self.ancho - subtitulo.get_width()) // 2, 230))
        siguiente = self.fuente_ayuda.render(
            "Próximo capítulo: La Batalla de las Campanas", True, (190, 188, 180)
        )
        pantalla.blit(siguiente, ((self.ancho - siguiente.get_width()) // 2, 290))
        ayuda = self.fuente_ayuda.render(
            "ENTER · Volver al menú principal", True, (220, 185, 120)
        )
        pantalla.blit(ayuda, ((self.ancho - ayuda.get_width()) // 2, 390))

    def _dibujar_overlay(self, pantalla, titulo, texto):
        capa = pygame.Surface((self.ancho, self.alto), pygame.SRCALPHA)
        capa.fill((0, 0, 0, 195))
        pantalla.blit(capa, (0, 0))

        fuente_titulo = pygame.font.SysFont("Georgia", 34, bold=True)
        render = fuente_titulo.render(titulo, True, (220, 185, 120))
        pantalla.blit(render, ((self.ancho - render.get_width()) // 2, 105))

        fuente = pygame.font.SysFont("Arial", 18)
        lineas = []
        for parrafo in texto.split("\n"):
            lineas.extend(self._envolver(parrafo, fuente, self.ancho - 100))

        y = 185
        for linea in lineas:
            render = fuente.render(linea, True, (240, 235, 225))
            pantalla.blit(render, ((self.ancho - render.get_width()) // 2, y))
            y += 34

        pie = self.fuente_ayuda.render("F1 / H · Cerrar ayuda", True, (220, 185, 120))
        pantalla.blit(pie, ((self.ancho - pie.get_width()) // 2, self.alto - 65))

    @staticmethod
    def _envolver(texto, fuente, ancho):
        palabras = texto.split()
        lineas = []
        actual = ""
        for palabra in palabras:
            prueba = palabra if not actual else actual + " " + palabra
            if fuente.size(prueba)[0] <= ancho:
                actual = prueba
            else:
                if actual:
                    lineas.append(actual)
                actual = palabra
        if actual:
            lineas.append(actual)
        return lineas
