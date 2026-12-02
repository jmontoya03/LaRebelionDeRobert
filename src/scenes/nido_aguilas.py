import os
import pygame


class NidoAguilasScene:
    """Exploración y tres conversaciones de Eddard en el Nido de Águilas."""

    BASE = "assets/backgrounds/capitulo_02/"

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.fuente = pygame.font.SysFont("Arial", 17)
        self.fuente_nombre = pygame.font.SysFont("Georgia", 19, bold=True)
        self.fuente_objetivo = pygame.font.SysFont("Arial", 15)
        self.dorado = (220, 185, 120)
        self.blanco = (240, 235, 225)

        self.fondo = self._cargar_fondo(
            self.BASE + "nido_aguilas_interior.png"
        )
        self.fondo_exterior = self._cargar_fondo(
            self.BASE + "nido_aguilas_exterior.png"
        )

        self.eddard_idle = self._cargar_personaje(
            "assets/characters/eddard/idle/idle_01.png"
        )
        self.eddard_walk = [
            self._cargar_personaje(
                f"assets/characters/eddard/walk/walk_{i:02d}.png"
            ) for i in range(1, 7)
        ]
        self.jon = self._cargar_personaje(
            "assets/characters/jon_arryn/idle/idle_01.png"
        )
        self.robert = self._cargar_personaje(
            "assets/characters/robert/idle/idle_01.png"
        )

        self.rect_jugador = pygame.Rect(115, 310, 55, 140)
        self.rect_jon = pygame.Rect(545, 310, 55, 140)
        self.rect_robert = pygame.Rect(785, 310, 55, 140)
        self.suelo_y = 450
        self.velocidad = 220
        self.direccion = 1
        self.frame_walk = 0
        self.tiempo_walk = 0.0

        self.progreso = 0
        self.dialogo = None
        self.indice_dialogo = 0
        self.terminada = False
        self.declaracion_final = False
        self.solicita_salir = False
        self.estado = "introduccion"
        self.tiempo_intro = 0.0
        self.reiniciar()

    def _cargar_fondo(self, ruta):
        if not os.path.isfile(ruta):
            return None
        try:
            return pygame.image.load(ruta).convert()
        except (pygame.error, OSError):
            return None

    def _cargar_personaje(self, ruta):
        if not os.path.isfile(ruta):
            return None
        try:
            original = pygame.image.load(ruta).convert_alpha()
            reducido = pygame.transform.smoothscale(original, (105, 140))
            lienzo = pygame.Surface((130, 140), pygame.SRCALPHA)
            lienzo.blit(reducido, (12, 0))
            return lienzo
        except (pygame.error, OSError):
            return None

    def reiniciar(self):
        self.rect_jugador.topleft = (115, 310)
        self.progreso = 0
        self.dialogo = None
        self.indice_dialogo = 0
        self.terminada = False
        self.declaracion_final = False
        self.frame_walk = 0
        self.tiempo_walk = 0.0
        self.estado = "introduccion"
        self.tiempo_intro = 0.0

    def _dialogos(self):
        if self.progreso == 0:
            return [
                ("Jon Arryn", "Ned, debo comunicarte algo terrible."),
                ("Eddard Stark", "¿Qué ha sucedido?"),
                ("Jon Arryn", "Tu padre y tu hermano han muerto por orden del rey."),
                ("Eddard Stark", "No... Brandon fue a buscar justicia."),
                ("Jon Arryn", "Aerys también exige tu cabeza y la de Robert."),
                ("Eddard Stark", "Entonces tampoco estamos a salvo aquí."),
            ]
        if self.progreso == 1:
            return [
                ("Robert Baratheon", "¡Ese maldito rey! ¡Primero Lyanna y ahora tu familia!"),
                ("Eddard Stark", "No sabemos dónde está mi hermana."),
                ("Robert Baratheon", "La encontraremos, Ned. Y los responsables responderán por ello."),
                ("Eddard Stark", "Si nos enfrentamos a la Corona, habrá una guerra."),
                ("Robert Baratheon", "Entonces será una guerra."),
            ]
        return [
            ("Jon Arryn", "El rey me exige que entregue a los hombres que he criado como hijos."),
            ("Robert Baratheon", "¿Cuál será tu respuesta?"),
            ("Jon Arryn", "No os entregaré."),
            ("Eddard Stark", "Aerys considerará esto una traición."),
            ("Jon Arryn", "Que así sea. Convocaré a mis vasallos."),
            ("Robert Baratheon", "Los Baratheon estarán contigo."),
            ("Eddard Stark", "Y el Norte también."),
        ]

    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return

        if self.estado == "introduccion":
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.estado = "exploracion"
            return

        if evento.key == pygame.K_e and self.dialogo is None and not self.declaracion_final:
            objetivo = self.rect_jon if self.progreso in (0, 2) else self.rect_robert
            if abs(self.rect_jugador.centerx - objetivo.centerx) <= 115:
                self.dialogo = self._dialogos()
                self.indice_dialogo = 0
            return

        if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.dialogo is not None:
                self.indice_dialogo += 1
                if self.indice_dialogo >= len(self.dialogo):
                    self.dialogo = None
                    self.progreso += 1
                    if self.progreso >= 3:
                        self.declaracion_final = True
                return

            if self.declaracion_final:
                self.terminada = True

    def actualizar(self, dt):
        if self.estado == "introduccion":
            self.tiempo_intro += dt
            if self.tiempo_intro >= 2.5:
                self.estado = "exploracion"
            return

        if self.dialogo is not None or self.declaracion_final or self.terminada:
            return

        teclas = pygame.key.get_pressed()
        direccion = 0
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direccion = -1
        elif teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direccion = 1

        if direccion:
            self.direccion = direccion
            self.rect_jugador.x += round(self.velocidad * direccion * dt)
            self.rect_jugador.x = max(
                25, min(self.rect_jugador.x, self.ancho - 80)
            )
            self.tiempo_walk += dt
            if self.tiempo_walk >= 0.13:
                self.tiempo_walk = 0.0
                self.frame_walk = (self.frame_walk + 1) % max(1, len(self.eddard_walk))
        else:
            self.frame_walk = 0
            self.tiempo_walk = 0.0

    def dibujar(self, pantalla):
        pantalla.fill((18, 20, 25))

        if self.estado == "introduccion":
            if self.fondo_exterior:
                pantalla.blit(self.fondo_exterior, (0, 0))
            capa = pygame.Surface((self.ancho, self.alto), pygame.SRCALPHA)
            capa.fill((0, 0, 0, 85))
            pantalla.blit(capa, (0, 0))
            titulo = pygame.font.SysFont("Georgia", 31, bold=True).render(
                "EL NIDO DE ÁGUILAS", True, self.dorado
            )
            pantalla.blit(titulo, ((self.ancho - titulo.get_width()) // 2, 185))
            subtitulo = self.fuente.render(
                "La decisión de Jon Arryn", True, self.blanco
            )
            pantalla.blit(subtitulo, ((self.ancho - subtitulo.get_width()) // 2, 235))
            return

        if self.fondo:
            pantalla.blit(self.fondo, (0, 0))

        self._dibujar_personaje(pantalla, self.jon, self.rect_jon)
        self._dibujar_personaje(pantalla, self.robert, self.rect_robert, -1)

        imagen = self.eddard_idle
        if self.frame_walk and self.eddard_walk:
            imagen = self.eddard_walk[self.frame_walk]
        self._dibujar_personaje(pantalla, imagen, self.rect_jugador, self.direccion)

        self._dibujar_objetivos(pantalla)

        if self.dialogo is not None:
            nombre, texto = self.dialogo[self.indice_dialogo]
            self._dibujar_dialogo(pantalla, nombre, texto)
        elif self.declaracion_final:
            self._dibujar_declaracion(pantalla)
        else:
            objetivo = self.rect_jon if self.progreso in (0, 2) else self.rect_robert
            nombre = "Jon Arryn" if self.progreso in (0, 2) else "Robert Baratheon"
            if abs(self.rect_jugador.centerx - objetivo.centerx) <= 115:
                aviso = self.fuente.render(f"E · Hablar con {nombre}", True, self.blanco)
                pantalla.blit(aviso, ((self.ancho - aviso.get_width()) // 2, 370))

    def _dibujar_personaje(self, pantalla, imagen, rect, direccion=1):
        if imagen is None:
            return
        dibujar = imagen if direccion >= 0 else pygame.transform.flip(imagen, True, False)
        destino = dibujar.get_rect(midbottom=(rect.centerx, self.suelo_y))
        pantalla.blit(dibujar, destino)

    def _dibujar_objetivos(self, pantalla):
        panel = pygame.Surface((340, 105), pygame.SRCALPHA)
        pygame.draw.rect(panel, (12, 14, 19, 210), panel.get_rect(), border_radius=7)
        pygame.draw.rect(panel, (190, 155, 91, 190), panel.get_rect(), 1, border_radius=7)
        titulo = self.fuente_nombre.render("CAPÍTULO II · EL NIDO DE ÁGUILAS", True, self.dorado)
        panel.blit(titulo, (12, 8))
        textos = [
            "Habla con Jon Arryn",
            "Reúnete con Robert",
            "Escucha la decisión de Jon Arryn",
        ]
        for i, texto in enumerate(textos):
            marca = "✓" if i < self.progreso else "○"
            color = (150, 215, 155) if i < self.progreso else self.blanco
            render = self.fuente_objetivo.render(f"{marca}  {texto}", True, color)
            panel.blit(render, (15, 36 + i * 20))
        pantalla.blit(panel, (16, 14))

    def _dibujar_dialogo(self, pantalla, nombre, texto):
        panel = pygame.Surface((self.ancho - 48, 125), pygame.SRCALPHA)
        pygame.draw.rect(panel, (12, 14, 19, 230), panel.get_rect(), border_radius=8)
        pygame.draw.rect(panel, (190, 155, 91, 220), panel.get_rect(), 2, border_radius=8)
        titulo = self.fuente_nombre.render(nombre, True, self.dorado)
        panel.blit(titulo, (18, 12))
        for i, linea in enumerate(self._ajustar_texto(texto, self.ancho - 90)[:2]):
            render = self.fuente.render(linea, True, self.blanco)
            panel.blit(render, (18, 48 + i * 22))
        ayuda = self.fuente_objetivo.render("ENTER · Continuar", True, self.blanco)
        panel.blit(ayuda, (panel.get_width() - ayuda.get_width() - 15, 98))
        pantalla.blit(panel, (24, self.alto - 145))

    def _dibujar_declaracion(self, pantalla):
        capa = pygame.Surface((self.ancho, self.alto), pygame.SRCALPHA)
        capa.fill((0, 0, 0, 170))
        pantalla.blit(capa, (0, 0))
        lineas = [
            ("282 DESPUÉS DE LA CONQUISTA", self.dorado, 30),
            ("LA REBELIÓN HA COMENZADO", self.blanco, 37),
            ("El halcón, el lobo y el venado desafían al dragón.", self.blanco, 20),
            ("ENTER · Continuar", self.dorado, 16),
        ]
        y = 150
        for texto, color, tamano in lineas:
            fuente = pygame.font.SysFont("Georgia", tamano, bold=True)
            render = fuente.render(texto, True, color)
            pantalla.blit(render, ((self.ancho - render.get_width()) // 2, y))
            y += 62

    def _ajustar_texto(self, texto, ancho):
        palabras = texto.split()
        lineas = []
        actual = ""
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
