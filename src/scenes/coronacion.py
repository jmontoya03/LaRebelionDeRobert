import pygame
import os


class CoronacionScene:

    def __init__(self, ancho, alto):

        self.ancho = ancho
        self.alto = alto

        self.indice = 0
        self.tiempo_momento = 0.0
        self.terminada = False

        # =====================================
        # CONFIGURACION DE LA CINEMATICA
        # =====================================

        self.duraciones = [3.0, 5.0, 6.0, 6.0]

        self.momentos = [
            {
                "titulo": "EL VENCEDOR",
                "lineas": [
                    "Rhaegar Targaryen ha vencido en las justas.",
                    "El príncipe debe elegir a la reina",
                    "del amor y la belleza."
                ]
            },
            {
                "titulo": "LAS ROSAS AZULES",
                "lineas": [
                    "Rhaegar avanza lentamente ante las tribunas.",
                    "Todos esperan que entregue la corona",
                    "a su esposa, Elia Martell."
                ]
            },
            {
                "titulo": "LA ELECCIÓN",
                "lineas": [
                    "El príncipe pasa de largo ante Elia.",
                    "Ante el asombro de los presentes, deposita",
                    "las rosas azules en el regazo de Lyanna Stark."
                ]
            },
            {
                "titulo": "UN REINO EN SILENCIO",
                "lineas": [
                    "Las sonrisas se desvanecen.",
                    "La inesperada elección conmociona al reino.",
                    "El futuro de Poniente jamás será el mismo."
                ]
            }
        ]

        # =====================================
        # FUENTES
        # =====================================

        self.fuente_titulo = pygame.font.SysFont(
            "Georgia", 30, bold=True
        )

        self.fuente_texto = pygame.font.SysFont(
            "Georgia", 21
        )

        self.fuente_ayuda = pygame.font.SysFont(
            "Arial", 15
        )

        # =====================================
        # FONDOS
        # =====================================

        self.fondo_justas = self.cargar_imagen(
            "assets/backgrounds/justas/fondo.png",
            (self.ancho, self.alto)
        )

        self.fondo_entrega = self.cargar_imagen(
            "assets/backgrounds/coronacion/entrega_corona.png",
            (self.ancho, self.alto)
        )

        self.fondo_reacciones = self.cargar_imagen(
            "assets/backgrounds/coronacion/reacciones.png",
            (self.ancho, self.alto)
        )

        # =====================================
        # RHAEGAR MONTADO
        # =====================================

        self.tamano_rhaegar = (200, 150)

        self.rhaegar_idle = self.cargar_imagen(
            "assets/characters/rhaegar/mounted/idle_01.png",
            self.tamano_rhaegar,
            invertir=True
        )

        # =====================================
        # ANIMACION DE CAMINATA
        # =====================================

        self.frames_walk = []

        for numero in range(1, 5):

            ruta = (
                "assets/characters/rhaegar/mounted/"
                f"walk/walk_{numero:02d}.png"
            )

            frame = self.cargar_imagen(
                ruta,
                self.tamano_rhaegar,
                invertir=True
            )

            if frame is not None:
                self.frames_walk.append(frame)

        self.intervalo_walk = 0.18

        # =====================================
        # CORONA DE ROSAS AZULES
        # =====================================

        self.corona = self.cargar_imagen(
            "assets/objects/coronacion/corona_rosas_azules.png",
            (40, 40)
        )

        # =====================================
        # POSICIONES EN LA ARENA
        # =====================================

        self.x_inicio = self.ancho - 150
        self.x_final = 210

        self.suelo = self.alto - 35

        # Posicion de la corona respecto al sprite
        self.offset_corona = (86, 54)

        # =====================================
        # FUNDIDOS
        # =====================================

        self.duracion_fundido = 0.45

        self.capa_fundido = pygame.Surface(
            (self.ancho, self.alto)
        )

        self.capa_fundido.fill((0, 0, 0))

        # Panel narrativo transparente
        self.panel = pygame.Surface(
            (self.ancho - 40, 108),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            self.panel,
            (12, 14, 20, 220),
            self.panel.get_rect(),
            border_radius=8
        )

        pygame.draw.rect(
            self.panel,
            (165, 135, 80, 200),
            self.panel.get_rect(),
            width=1,
            border_radius=8
        )

    # =========================================
    # CARGAR IMAGENES
    # =========================================

    def cargar_imagen(
        self, ruta, tamano, invertir=False
    ):

        if not os.path.isfile(ruta):
            print(f"Recurso no encontrado: {ruta}")
            return None

        try:

            imagen = pygame.image.load(
                ruta
            ).convert_alpha()

            imagen = pygame.transform.smoothscale(
                imagen, tamano
            )

            if invertir:
                imagen = pygame.transform.flip(
                    imagen, True, False
                )

            return imagen

        except (pygame.error, OSError) as error:

            print(f"Error cargando {ruta}: {error}")

            return None

    # =========================================
    # REINICIAR CINEMATICA
    # =========================================

    def reiniciar(self):

        self.indice = 0
        self.tiempo_momento = 0.0
        self.terminada = False

    # =========================================
    # ACTUALIZAR CINEMATICA
    # =========================================

    def actualizar(self, dt):

        if self.terminada:
            return True

        self.tiempo_momento += dt

        while (
            self.tiempo_momento
            >= self.duraciones[self.indice]
        ):

            self.tiempo_momento -= (
                self.duraciones[self.indice]
            )

            if self.indice == len(self.momentos) - 1:

                self.terminada = True
                self.tiempo_momento = (
                    self.duraciones[self.indice]
                )

                break

            self.indice += 1

        return self.terminada

    # =========================================
    # OBTENER PROGRESO DEL MOMENTO
    # =========================================

    def obtener_progreso(self):

        return max(
            0.0,
            min(
                1.0,
                self.tiempo_momento
                / self.duraciones[self.indice]
            )
        )

    # =========================================
    # OBTENER SPRITE DE RHAEGAR
    # =========================================

    def obtener_sprite_rhaegar(self):

        if self.indice == 1 and self.frames_walk:

            numero_frame = int(
                self.tiempo_momento
                / self.intervalo_walk
            ) % len(self.frames_walk)

            return self.frames_walk[numero_frame]

        return self.rhaegar_idle

    # =========================================
    # DIBUJAR FONDO
    # =========================================

    def dibujar_fondo(self, pantalla):

        fondo = self.fondo_justas

        if self.indice == 2:

            if self.fondo_entrega is not None:
                fondo = self.fondo_entrega

        elif self.indice == 3:

            if self.fondo_reacciones is not None:
                fondo = self.fondo_reacciones

            elif self.fondo_entrega is not None:
                fondo = self.fondo_entrega

        if fondo is not None:
            pantalla.blit(fondo, (0, 0))

        else:
            pantalla.fill((27, 29, 40))

    # =========================================
    # DIBUJAR RHAEGAR Y LA CORONA
    # =========================================

    def dibujar_rhaegar(self, pantalla):

        sprite = self.obtener_sprite_rhaegar()

        if sprite is None:
            return

        progreso = self.obtener_progreso()

        # Momento 1: Rhaegar permanece quieto
        if self.indice == 0:

            caballo_x = self.x_inicio

        # Momento 2: Camina hacia Lyanna
        elif self.indice == 1:

            caballo_x = (
                self.x_inicio
                + (self.x_final - self.x_inicio)
                * progreso
            )

        else:

            caballo_x = self.x_final

        posicion = sprite.get_rect(
            midbottom=(
                int(caballo_x),
                self.suelo
            )
        )

        # Sombra del caballo
        sombra = pygame.Surface(
            (150, 20),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            sombra,
            (0, 0, 0, 75),
            sombra.get_rect()
        )

        pantalla.blit(
            sombra,
            (
                posicion.centerx - 75,
                self.suelo - 12
            )
        )

        # Dibujar caballo y jinete
        pantalla.blit(sprite, posicion)

        # Dibujar corona en las manos
        if self.corona is not None:

            corona_x = (
                posicion.x + self.offset_corona[0]
            )

            corona_y = (
                posicion.y + self.offset_corona[1]
            )

            posicion_corona = self.corona.get_rect(
                center=(corona_x, corona_y)
            )

            pantalla.blit(
                self.corona,
                posicion_corona
            )

    # =========================================
    # INTERFAZ CINEMATOGRAFICA
    # =========================================

    def dibujar_interfaz(self, pantalla):

        momento = self.momentos[self.indice]

        # Barra cinematografica superior
        barra_superior = pygame.Surface(
            (self.ancho, 65),
            pygame.SRCALPHA
        )

        barra_superior.fill((0, 0, 0, 190))

        pantalla.blit(
            barra_superior,
            (0, 0)
        )

        # Titulo
        titulo = self.fuente_titulo.render(
            momento["titulo"],
            True,
            (225, 195, 140)
        )

        pantalla.blit(
            titulo,
            (
                (self.ancho - titulo.get_width()) // 2,
                15
            )
        )

        # Panel narrativo superior
        panel_y = 72

        pantalla.blit(
            self.panel,
            (20, panel_y)
        )

        for numero, linea in enumerate(
            momento["lineas"]
        ):

            texto = self.fuente_texto.render(
                linea,
                True,
                (240, 235, 225)
            )

            pantalla.blit(
                texto,
                (
                    (self.ancho - texto.get_width()) // 2,
                    panel_y + 12 + numero * 27
                )
            )

        # Barra inferior
        pygame.draw.rect(
            pantalla,
            (12, 14, 20),
            (
                0,
                self.alto - 30,
                self.ancho,
                30
            )
        )

        ayuda = self.fuente_ayuda.render(
            f"Momento {self.indice + 1} de 4"
            "  |  Secuencia automática"
            "  |  ESC - Volver",
            True,
            (205, 195, 180)
        )

        pantalla.blit(
            ayuda,
            (
                (self.ancho - ayuda.get_width()) // 2,
                self.alto - 23
            )
        )

        # Barra de progreso general
        tiempo_total = sum(
            self.duraciones
        )

        tiempo_actual = (
            sum(self.duraciones[:self.indice])
            + self.tiempo_momento
        )

        progreso_total = min(
            1.0,
            tiempo_actual / tiempo_total
        )

        pygame.draw.rect(
            pantalla,
            (65, 55, 45),
            (0, self.alto - 3, self.ancho, 3)
        )

        pygame.draw.rect(
            pantalla,
            (205, 170, 100),
            (
                0,
                self.alto - 3,
                int(self.ancho * progreso_total),
                3
            )
        )

    # =========================================
    # TRANSICIONES CINEMATOGRAFICAS
    # =========================================

    def dibujar_fundido(self, pantalla):

        restante = (
            self.duraciones[self.indice]
            - self.tiempo_momento
        )

        alfa = 0

        # Entrada desde negro
        # No fundir entre el reposo y la caminata
        if self.indice != 1:

            if (
                self.tiempo_momento
                < self.duracion_fundido
            ):

                alfa = int(
                    255 * (
                        1 - self.tiempo_momento
                        / self.duracion_fundido
                    )
                )

        # Salida hacia negro
        if self.indice != 0:

            if restante < self.duracion_fundido:

                alfa = max(
                    alfa,
                    int(
                        255 * (
                            1 - restante
                            / self.duracion_fundido
                        )
                    )
                )

        alfa = max(0, min(255, alfa))

        if alfa > 0:

            self.capa_fundido.set_alpha(alfa)

            pantalla.blit(
                self.capa_fundido,
                (0, 0)
            )

    # =========================================
    # DIBUJAR CINEMATICA COMPLETA
    # =========================================

    def dibujar(self, pantalla):

        self.dibujar_fondo(pantalla)

        # Rhaegar aparece durante los dos
        # primeros momentos de la cinematica.

        mostrar_rhaegar = (
            self.indice == 0
            or self.indice == 1
        )

        # Respaldo mientras no existan
        # las ilustraciones cinematograficas.

        if (
            self.indice == 2
            and self.fondo_entrega is None
        ):
            mostrar_rhaegar = True

        if (
            self.indice == 3
            and self.fondo_reacciones is None
            and self.fondo_entrega is None
        ):
            mostrar_rhaegar = True

        if mostrar_rhaegar:

            self.dibujar_rhaegar(pantalla)

        self.dibujar_interfaz(pantalla)

        self.dibujar_fundido(pantalla)