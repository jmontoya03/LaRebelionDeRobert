import os
import pygame

from src.entities.robert import Robert
from src.systems.army_manager import ArmyManager, PUERTO_GAVIOTA, REFUGIO_ESTIVAL


class BatallaScene:
    """Combate lateral reutilizable para Puerto Gaviota y Refugio Estival."""

    FONDOS = {
        "puerto": "assets/backgrounds/capitulo_02/puerto_gaviota.png",
        "refugio": "assets/backgrounds/capitulo_02/refugio_estival.png",
    }

    def __init__(self, ancho, alto, encuentro):
        self.ancho = ancho
        self.alto = alto
        self.encuentro = encuentro
        self.fuente = pygame.font.SysFont("Arial", 17)
        self.fuente_titulo = pygame.font.SysFont("Georgia", 25, bold=True)
        self.fuente_nombre = pygame.font.SysFont("Georgia", 19, bold=True)
        self.fuente_pequena = pygame.font.SysFont("Arial", 13)
        self.dorado = (220, 185, 120)
        self.blanco = (240, 235, 225)
        self.rojo = (190, 75, 65)
        self.gris = (190, 188, 180)

        self.fondo = None
        self.world_width = 1920
        self.suelo_y = 450
        self.jugador = None
        self.ejercito = None
        self.camara_x = 0
        self.estado = "intro"
        self.indice_dialogo = 0
        self.dialogos = []
        self.terminada = False
        self.mostrar_controles = False
        self.reiniciar()

    def reiniciar(self):
        ruta = self.FONDOS[self.encuentro]
        if os.path.isfile(ruta):
            try:
                self.fondo = pygame.image.load(ruta).convert()
                self.world_width = self.fondo.get_width()
            except (pygame.error, OSError):
                self.fondo = None

        self.jugador = Robert(150, self.suelo_y, self.world_width)
        etapas = PUERTO_GAVIOTA if self.encuentro == "puerto" else REFUGIO_ESTIVAL
        self.ejercito = ArmyManager(etapas, self.suelo_y, self.world_width)
        self.camara_x = 0
        self.terminada = False
        self.mostrar_controles = False
        self.indice_dialogo = 0

        if self.encuentro == "puerto":
            self.estado = "intro"
            self.dialogos = [
                ("Jon Arryn", "Los Grafton se mantienen leales a Aerys. No nos permitirán atravesar el puerto."),
                ("Robert Baratheon", "Entonces abriremos nosotros las puertas."),
                ("Jon Arryn", "No subestimes a sus defensores."),
                ("Robert Baratheon", "¡Por el Valle, por el Norte y por nuestras casas!"),
            ]
        else:
            self.estado = "intro"
            self.dialogos = [
                ("Robert Baratheon", "¡Que vengan todos los que aún sirven al dragón! ¡Las Tierras de la Tormenta responderán a su verdadero señor!"),
            ]

    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return

        if evento.key in (pygame.K_F1, pygame.K_h):
            self.mostrar_controles = not self.mostrar_controles
            return

        if self.mostrar_controles and evento.key in (pygame.K_ESCAPE, pygame.K_RETURN):
            self.mostrar_controles = False
            return

        if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.estado == "intro":
                self.indice_dialogo += 1
                if self.indice_dialogo >= len(self.dialogos):
                    self.estado = "jugando"
                return

            if self.estado == "victoria":
                self.terminada = True
                return

            if self.estado == "derrota":
                if evento.key == pygame.K_RETURN:
                    self.reiniciar()
                return

        if self.estado == "jugando":
            if evento.key == pygame.K_j:
                self.jugador.iniciar_ataque(fuerte=False)
            elif evento.key == pygame.K_k:
                self.jugador.iniciar_ataque(fuerte=True)

    def actualizar(self, dt):
        if self.terminada or self.mostrar_controles:
            return

        if self.estado == "intro":
            return
        if self.estado in ("victoria", "derrota"):
            self.jugador.actualizar(dt)
            return

        teclas = pygame.key.get_pressed()
        direccion = 0
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direccion = -1
        elif teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direccion = 1

        self.jugador.establecer_bloqueo(teclas[pygame.K_l])
        self.jugador.mover(direccion, dt)

        self.jugador.actualizar(dt)
        self.ejercito.actualizar(dt, self.jugador)
        self.ejercito.aplicar_ataque_jugador(self.jugador)

        if self.jugador.vida <= 0:
            self.estado = "derrota"
        elif self.ejercito.completado:
            self.jugador.iniciar_victoria()
            self.estado = "victoria"

        self.camara_x = int(self.jugador.rect.centerx - self.ancho * 0.42)
        self.camara_x = max(0, min(self.camara_x, self.world_width - self.ancho))

    def saltar(self):
        if self.estado == "jugando":
            self.jugador.saltar()

    def dibujar(self, pantalla):
        if self.fondo:
            pantalla.blit(self.fondo, (-self.camara_x, 0))
        else:
            pantalla.fill((40, 42, 45))

        self.ejercito.dibujar(pantalla, self.camara_x)
        self.jugador.dibujar(pantalla, self.camara_x)
        self._dibujar_hud(pantalla)

        if self.estado == "intro":
            nombre, texto = self.dialogos[self.indice_dialogo]
            self._dibujar_panel(pantalla, nombre, texto)
        elif self.estado == "victoria":
            if self.encuentro == "puerto":
                texto = "¡Puerto Gaviota es nuestro! Que Aerys sepa que los hombres libres de Poniente no se arrodillarán ante su locura."
                titulo = "PUERTO GAVIOTA CONQUISTADO"
            else:
                texto = "Tres ejércitos fueron derrotados en una sola jornada. La fama de Robert comenzó a extenderse por Poniente."
                titulo = "VICTORIA EN REFUGIO ESTIVAL"
            self._dibujar_capa(pantalla, 155)
            self._dibujar_centrado(pantalla, titulo, 185, self.dorado, 31)
            self._dibujar_panel(pantalla, "Narrador" if self.encuentro == "refugio" else "Robert Baratheon", texto)
        elif self.estado == "derrota":
            self._dibujar_capa(pantalla, 170)
            self._dibujar_centrado(pantalla, "ROBERT HA CAÍDO", 185, self.rojo, 34)
            self._dibujar_centrado(pantalla, "ENTER · Reintentar encuentro", 250, self.blanco, 18)

        if self.ejercito.intermedio and self.estado == "jugando":
            self._dibujar_capa(pantalla, 105)
            self._dibujar_centrado(
                pantalla, "ZONA DESPEJADA",
                190, self.dorado, 28
            )
            self._dibujar_centrado(
                pantalla, self.ejercito.proxima_etapa,
                235, self.blanco, 19
            )

        if self.mostrar_controles:
            self._dibujar_controles(pantalla)

    def _dibujar_hud(self, pantalla):
        pygame.draw.rect(pantalla, (12, 14, 19), (15, 14, 300, 70), border_radius=7)
        pygame.draw.rect(pantalla, (190, 155, 91), (15, 14, 300, 70), 1, border_radius=7)

        nombre = self.fuente_nombre.render("ROBERT BARATHEON", True, self.blanco)
        pantalla.blit(nombre, (27, 20))
        pygame.draw.rect(pantalla, (65, 35, 35), (27, 52, 270, 13), border_radius=4)
        ancho = int(270 * self.jugador.vida / self.jugador.vida_maxima)
        if ancho:
            pygame.draw.rect(pantalla, (170, 55, 48), (27, 52, ancho, 13), border_radius=4)

        etapa = self.fuente.render(
            f"{self.ejercito.nombre_etapa}  ·  "
            f"Etapa {min(self.ejercito.indice_etapa + 1, self.ejercito.total_etapas)}/{self.ejercito.total_etapas}",
            True, self.blanco
        )
        pantalla.blit(etapa, (self.ancho - etapa.get_width() - 18, 22))

        ayuda = self.fuente_pequena.render(
            "A/D o flechas: mover   ESPACIO: saltar   J: normal (20)   K: fuerte (35)   L: bloquear (70%)   F1/H: ayuda",
            True, self.blanco
        )
        banda = pygame.Surface((self.ancho - 20, 23), pygame.SRCALPHA)
        banda.fill((10, 12, 16, 190))
        pantalla.blit(banda, (10, self.alto - 28))
        pantalla.blit(ayuda, (16, self.alto - 25))

        if self.ejercito.enemigos and not all(
            enemigo.visual_disponible for enemigo in self.ejercito.enemigos
        ):
            pendiente = self.fuente_pequena.render(
                "AVISO: sprites de enemigos pendientes; la IA y las colisiones ya están preparadas.",
                True, self.dorado
            )
            pantalla.blit(pendiente, (18, 95))

    def _dibujar_panel(self, pantalla, nombre, texto):
        panel = pygame.Surface((self.ancho - 48, 126), pygame.SRCALPHA)
        pygame.draw.rect(panel, (12, 14, 19, 230), panel.get_rect(), border_radius=8)
        pygame.draw.rect(panel, (190, 155, 91, 220), panel.get_rect(), 2, border_radius=8)
        titulo = self.fuente_nombre.render(nombre, True, self.dorado)
        panel.blit(titulo, (18, 12))
        for i, linea in enumerate(self._ajustar(texto, self.ancho - 90)[:3]):
            render = self.fuente.render(linea, True, self.blanco)
            panel.blit(render, (18, 45 + i * 22))
        ayuda = self.fuente_pequena.render("ENTER / ESPACIO · Continuar", True, self.gris)
        panel.blit(ayuda, (panel.get_width() - ayuda.get_width() - 14, 103))
        pantalla.blit(panel, (24, self.alto - 142))

    def _dibujar_controles(self, pantalla):
        self._dibujar_capa(pantalla, 190)
        textos = [
            "CONTROLES DE COMBATE",
            "A / D o flechas  ·  Moverse",
            "ESPACIO  ·  Saltar",
            "J  ·  Ataque normal (20 de daño)",
            "K  ·  Ataque fuerte (35 de daño)",
            "L  ·  Bloquear (reduce 70% del daño frontal)",
            "F1 / H  ·  Cerrar ayuda",
        ]
        y = 130
        for i, texto in enumerate(textos):
            tamano = 28 if i == 0 else 19
            fuente = pygame.font.SysFont("Georgia" if i == 0 else "Arial", tamano, bold=(i == 0))
            render = fuente.render(texto, True, self.dorado if i == 0 else self.blanco)
            pantalla.blit(render, ((self.ancho - render.get_width()) // 2, y))
            y += 43

    def _dibujar_capa(self, pantalla, alpha):
        capa = pygame.Surface((self.ancho, self.alto), pygame.SRCALPHA)
        capa.fill((0, 0, 0, alpha))
        pantalla.blit(capa, (0, 0))

    def _dibujar_centrado(self, pantalla, texto, y, color, tamano):
        fuente = pygame.font.SysFont("Georgia", tamano, bold=True)
        render = fuente.render(texto, True, color)
        pantalla.blit(render, ((self.ancho - render.get_width()) // 2, y))

    def _ajustar(self, texto, ancho):
        palabras = texto.split()
        lineas, actual = [], ""
        for palabra in palabras:
            prueba = palabra if not actual else actual + " " + palabra
            if self.fuente.size(prueba)[0] <= ancho:
                actual = prueba
            else:
                if actual:
                    lineas.append(actual)
                actual = palabra
        if actual:
            lineas.append(actual)
        return lineas
