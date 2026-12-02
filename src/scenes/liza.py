from src.systems.audio import audio
import pygame
import math

from src.entities.rider import Rider
from src.systems.joust import JoustSystem


class LizaScene:

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

        # Fondo del torneo de Harrenhal
        self.fondo = pygame.image.load(
            "assets/backgrounds/justas/fondo.png"
        ).convert()

        # Altura de los caballeros en la arena
        self.altura_arena = 450

        self.rhaegar = Rider(
            "Rhaegar Targaryen",
            100, self.altura_arena, 1
        )

        self.rival = Rider(
            "Yohn Royce",
            760, self.altura_arena, -1
        )

        self.justa = JoustSystem()

        # Sprite independiente de la lanza
        imagen_lanza = pygame.image.load(
            "assets/characters/rhaegar/mounted/lanza.png"
        ).convert_alpha()

        self.lanza = pygame.transform.smoothscale(
            imagen_lanza,
            (160, 24)
        )

        # Punto de anclaje dentro de la lanza
        self.anclaje_lanza = pygame.Vector2(28, 12)

        # Distancia aproximada desde la mano a la punta
        self.longitud_lanza = 130


        # Puntuación provisional de los rivales
        self.dificultades = [
            [1, 1, 2],  # Yohn Royce
            [1, 2, 2],  # Arthur Dayne
            [1, 2, 3]   # Barristan Selmy
        ]

        # Precisión necesaria para cada rival
        self.configuracion_rivales = [
            {
                "altura": 0,
                "distancia_min": 155,
                "distancia_max": 260,
                "tolerancia_altura": 20,
                "tolerancia_perfecta": 10,
                "margen_perfecto": 20
            },
            {
                "altura": -10,
                "distancia_min": 155,
                "distancia_max": 225,
                "tolerancia_altura": 15,
                "tolerancia_perfecta": 5,
                "margen_perfecto": 12
            },
            {
                "altura": 15,
                "distancia_min": 155,
                "distancia_max": 245,
                "tolerancia_altura": 20,
                "tolerancia_perfecta": 10,
                "margen_perfecto": 22
            }
        ]

        # Fuentes de la interfaz de combate
        self.fuente = pygame.font.SysFont("Arial", 20)

        self.fuente_nombres = pygame.font.SysFont(
            "Georgia", 19, bold=True
        )

        self.fuente_puntos = pygame.font.SysFont(
            "Arial", 26, bold=True
        )

        self.fuente_mensaje = pygame.font.SysFont(
            "Arial", 18, bold=True
        )

        # Colores de la interfaz
        self.dorado = (220, 185, 120)
        self.blanco = (240, 235, 225)
        self.verde = (110, 220, 140)
        self.rojo = (235, 115, 100)

        # Modo de visualizacion de hitboxes
        self.mostrar_hitboxes = False

        self.reiniciar()

    def reiniciar(self):
        self.justa.reiniciar()
        self.justa.iniciar_combate()

        self.torneo_completado = False
        self.tiempo_transicion = 0.0

        self.rhaegar.reiniciar(100, self.altura_arena)
        self.rival.reiniciar(760, self.altura_arena)
        self.rival.cambiar_caballero(
            self.justa.rivales[0]
        )

        self.preparar_pasada()

    def preparar_pasada(self):
        self.rhaegar.reiniciar(100, self.altura_arena)
        self.rival.reiniciar(760, self.altura_arena)

        self.pasada_iniciada = False
        self.pasada_terminada = False
        self.pasada_registrada = False

        self.altura_lanza = 0
        self.ataque_realizado = False
        self.puntos_ataque = 0
        self.mensaje_ataque = ""
        # Efectos de impacto y derribo
        self.tiempo_impacto = 0.0
        self.duracion_impacto = 0.5

        self.rival_derribado = False
        self.progreso_caida = 0.0
        self.duracion_caida = 0.7


    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return

        # Activar o desactivar las hitboxes
        if evento.key in (
            pygame.K_F2,
            pygame.K_b
        ):
            self.mostrar_hitboxes = (
                not self.mostrar_hitboxes
            )
            return


        # Iniciar pasada o ejecutar ataque
        if evento.key == pygame.K_SPACE:

            if not self.justa.activo:
                return

            if not self.pasada_iniciada:
                self.rhaegar.iniciar_movimiento()
                self.rival.iniciar_movimiento()
                self.pasada_iniciada = True

            elif (
                not self.pasada_terminada
                and not self.ataque_realizado
            ):
                self.ejecutar_ataque()

        # Ajustar altura de la lanza
        elif evento.key == pygame.K_UP:
            if (
                self.pasada_iniciada
                and not self.ataque_realizado
            ):
                self.altura_lanza = max(
                    -30, self.altura_lanza - 5
                )

        elif evento.key == pygame.K_DOWN:
            if (
                self.pasada_iniciada
                and not self.ataque_realizado
            ):
                self.altura_lanza = min(
                    30, self.altura_lanza + 5
                )

        # Siguiente pasada, rival o nuevo torneo
        elif evento.key == pygame.K_r:

            # Esperar a que termine el derribo
            if (
                self.rival_derribado
                and self.progreso_caida < 1.0
            ):
                return

            if (
                self.pasada_iniciada
                and not self.pasada_terminada
            ):
                return

            if self.torneo_completado:
                return

            if not self.justa.activo:

                if self.justa.resultado == "victoria":
                    self.torneo_completado = (
                        self.justa.siguiente_rival()
                    )

                    if self.torneo_completado:
                        return

                self.justa.iniciar_combate()

                self.rival.cambiar_caballero(
                    self.justa.rivales[
                        self.justa.rival_actual
                    ]
                )

            self.preparar_pasada()

    def obtener_zonas_impacto(self):

        hitboxes = self.rival.obtener_hitboxes()
        torso = hitboxes["torso"]

        # Ampliar ligeramente la zona normal
        zona_normal = torso.inflate(20, 16)

        # Reducir la zona para impactos perfectos
        zona_perfecta = torso.inflate(-14, -16)

        return zona_normal, zona_perfecta

    def evaluar_impacto(self):

        # Sistema nuevo para rivales con sprites
        if self.rival.sprite is not None:

            punta = self.obtener_punta_lanza()

            zona_normal, zona_perfecta = (
                self.obtener_zonas_impacto()
            )

            punto = (
                round(punta.x),
                round(punta.y)
            )

            if zona_perfecta.collidepoint(punto):
                return 3

            if zona_normal.collidepoint(punto):
                return 1

            return 0

        # Sistema anterior para rivales provisionales
        distancia = (
            self.rival.rect.centerx
            - self.rhaegar.rect.centerx
        )

        config = self.configuracion_rivales[
            self.justa.rival_actual
        ]

        error_altura = abs(
            self.altura_lanza - config["altura"]
        )

        distancia_ideal = (
            config["distancia_min"]
            + config["distancia_max"]
        ) / 2

        error_distancia = abs(
            distancia - distancia_ideal
        )

        if (
            error_distancia <= config["margen_perfecto"]
            and error_altura <= config["tolerancia_perfecta"]
        ):
            return 3

        if (
            config["distancia_min"]
            <= distancia
            <= config["distancia_max"]
            and error_altura <= config["tolerancia_altura"]
        ):
            return 1

        return 0

    def ejecutar_ataque(self):

        self.ataque_realizado = True

        # Evaluar la colision de la lanza
        self.puntos_ataque = self.evaluar_impacto()

        if self.puntos_ataque == 3:

            self.mensaje_ataque = "¡IMPACTO PERFECTO!"

            self.rival_derribado = True
            self.progreso_caida = 0.001

            self.rival.iniciar_caida()

        elif self.puntos_ataque == 1:

            self.mensaje_ataque = "Impacto normal"

        else:

            self.mensaje_ataque = "¡Fallaste el golpe!"

        # Activar el destello de impacto
        if self.puntos_ataque > 0:

            audio.reproducir("justas")

            self.posicion_impacto = (
                self.obtener_punta_lanza()
            )

            self.tiempo_impacto = self.duracion_impacto

    def actualizar(self, dt):

        # Cuenta regresiva para cambiar a la coronación
        if self.torneo_completado:
            self.tiempo_transicion = max(
                0.0,
                self.tiempo_transicion - dt
            )

        # Actualizar el destello
        if self.tiempo_impacto > 0:
            self.tiempo_impacto = max(
                0.0,
                self.tiempo_impacto - dt
            )

        # Actualizar la caída
        if self.rival_derribado and self.progreso_caida < 1.0:
            self.progreso_caida = min(
                1.0,
                self.progreso_caida + dt / self.duracion_caida
            )

        if not self.pasada_iniciada:
            return

        if self.pasada_terminada:
            return

        self.rhaegar.actualizar(dt)
        self.rival.actualizar(dt)

        distancia = (
            self.rival.rect.centerx
            - self.rhaegar.rect.centerx
        )

        # Distancia final de aproximacion
        limite = 90 if self.rival.sprite is not None else 150

        if distancia <= limite:

            self.rhaegar.detener()
            self.rival.detener()

            self.pasada_terminada = True

            if not self.ataque_realizado:
                self.ataque_realizado = True
                self.puntos_ataque = 0
                self.mensaje_ataque = (
                    "No atacaste a tiempo"
                )

            # Registrar la pasada una sola vez
            if not self.pasada_registrada:

                indice_rival = self.justa.rival_actual
                indice_pasada = self.justa.pasada_actual

                puntos_rival = self.dificultades[
                    indice_rival
                ][indice_pasada]

                self.justa.registrar_pasada(
                    self.puntos_ataque,
                    puntos_rival
                )

                # Detectar la victoria sobre Barristan Selmy
                ultimo_rival = (
                    self.justa.rival_actual
                    == len(self.justa.rivales) - 1
                )

                if (
                    ultimo_rival
                    and self.justa.resultado == "victoria"
                ):
                    self.torneo_completado = True
                    self.tiempo_transicion = 2.0


                self.pasada_registrada = True

    def dibujar(self, pantalla):

        pantalla.blit(self.fondo, (0, 0))

        self.dibujar_combate(pantalla)

        if self.mostrar_hitboxes:
            self.dibujar_hitboxes(pantalla)

        self.dibujar_interfaz(pantalla)

    def dibujar_combate(self, pantalla):

        self.rhaegar.dibujar(
            pantalla, (145, 45, 55)
        )

        self.rival.dibujar(
            pantalla,
            (170, 175, 185),
            self.progreso_caida if self.rival_derribado else 0.0
        )

        # Destello de impacto
        if self.tiempo_impacto > 0:
            impacto_x = round(self.posicion_impacto.x)
            impacto_y = round(self.posicion_impacto.y)

            pygame.draw.circle(
                pantalla,
                (255, 220, 80),
                (impacto_x, impacto_y),
                24,
                4
            )

            pygame.draw.circle(
                pantalla,
                (255, 245, 190),
                (impacto_x, impacto_y),
                9
            )

        self.dibujar_lanza(pantalla)

    def obtener_punta_lanza(self):

        mano = self.rhaegar.obtener_posicion_mano()

        angulo = math.degrees(
            math.atan2(
                self.altura_lanza,
                self.longitud_lanza
            )
        )

        punta_local = pygame.Vector2(
            self.lanza.get_width() - 1,
            self.lanza.get_height() / 2
        )

        desplazamiento = (
            punta_local - self.anclaje_lanza
        )

        desplazamiento = desplazamiento.rotate(
            angulo
        )

        return mano + desplazamiento


    def dibujar_lanza(self, pantalla):

        # Posicion de la mano de Rhaegar
        mano = self.rhaegar.obtener_posicion_mano()

        # Calcular el angulo segun la altura elegida
        angulo = math.degrees(
            math.atan2(
                self.altura_lanza,
                self.longitud_lanza
            )
        )

        # Rotar la imagen de la lanza
        lanza_rotada = pygame.transform.rotate(
            self.lanza,
            -angulo
        )

        # Centro de la imagen original
        centro_original = pygame.Vector2(
            self.lanza.get_width() / 2,
            self.lanza.get_height() / 2
        )

        # Distancia desde el anclaje al centro
        desplazamiento = (
            centro_original - self.anclaje_lanza
        )

        # Rotar el desplazamiento
        desplazamiento = desplazamiento.rotate(
            angulo
        )

        # Mantener la empuñadura en la mano
        centro_rotado = mano + desplazamiento

        posicion = lanza_rotada.get_rect(
            center=(
                round(centro_rotado.x),
                round(centro_rotado.y)
            )
        )

        pantalla.blit(
            lanza_rotada,
            posicion
        )

    def dibujar_hitboxes(self, pantalla):

        colores = {
            "cabeza": (255, 220, 50),
            "torso": (255, 70, 70),
            "caballo": (70, 150, 255)
        }

        for caballero in (
            self.rhaegar,
            self.rival
        ):

            # No mostrar las hitboxes del rival caido
            if (
                caballero is self.rival
                and self.rival_derribado
            ):
                continue

            hitboxes = caballero.obtener_hitboxes()

            for nombre, rect in hitboxes.items():

                pygame.draw.rect(
                    pantalla,
                    colores[nombre],
                    rect,
                    2
                )

            # Rectangulo original de movimiento
            pygame.draw.rect(
                pantalla,
                (255, 255, 255),
                caballero.rect,
                1
            )

        # Mostrar las zonas reales de impacto
        if (
            self.rival.sprite is not None
            and not self.rival_derribado
        ):

            zona_normal, zona_perfecta = (
                self.obtener_zonas_impacto()
            )

            pygame.draw.rect(
                pantalla,
                (255, 180, 40),
                zona_normal,
                2
            )

            pygame.draw.rect(
                pantalla,
                (50, 255, 100),
                zona_perfecta,
                2
            )

        # Punta dinamica de la lanza
        punta = self.obtener_punta_lanza()

        pygame.draw.circle(
            pantalla,
            (50, 255, 100),
            (round(punta.x), round(punta.y)),
            5
        )


    def dibujar_panel(self, pantalla, rect):

        superficie = pygame.Surface(
            rect.size,
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            superficie,
            (20, 23, 29, 230),
            superficie.get_rect(),
            border_radius=8
        )

        pygame.draw.rect(
            superficie,
            self.dorado,
            superficie.get_rect(),
            1,
            border_radius=8
        )

        pantalla.blit(superficie, rect.topleft)

    def dibujar_interfaz(self, pantalla):

        # ===================================
        # MARCADOR SUPERIOR
        # ===================================

        panel_marcador = pygame.Rect(
            15, 10, self.ancho - 30, 62
        )

        self.dibujar_panel(
            pantalla,
            panel_marcador
        )

        # Nombre de Rhaegar
        nombre_jugador = self.fuente_nombres.render(
            "RHAEGAR TARGARYEN",
            True,
            self.dorado
        )

        pantalla.blit(nombre_jugador, (30, 17))

        # Puntos de Rhaegar
        puntos_jugador = self.fuente_puntos.render(
            f"{self.justa.puntos_jugador} puntos",
            True,
            self.blanco
        )

        pantalla.blit(puntos_jugador, (30, 38))

        # Nombre del rival
        nombre_rival = self.fuente_nombres.render(
            self.rival.nombre.upper(),
            True,
            self.dorado
        )

        pantalla.blit(
            nombre_rival,
            nombre_rival.get_rect(
                topright=(self.ancho - 30, 17)
            )
        )

        # Puntos del rival
        puntos_rival = self.fuente_puntos.render(
            f"{self.justa.puntos_rival} puntos",
            True,
            self.blanco
        )

        pantalla.blit(
            puntos_rival,
            puntos_rival.get_rect(
                topright=(self.ancho - 30, 38)
            )
        )

        # Numero de pasada
        numero_pasada = min(
            self.justa.pasada_actual + 1,
            3
        )

        texto_pasada = self.fuente.render(
            f"PASADA {numero_pasada} / 3",
            True,
            self.dorado
        )

        pantalla.blit(
            texto_pasada,
            texto_pasada.get_rect(
                center=(self.ancho // 2, 27)
            )
        )

        # Progreso del torneo
        numero_rival = min(
            self.justa.rival_actual + 1,
            len(self.justa.rivales)
        )

        texto_rival = self.fuente.render(
            f"Rival {numero_rival} de "
            f"{len(self.justa.rivales)}",
            True,
            self.blanco
        )

        pantalla.blit(
            texto_rival,
            texto_rival.get_rect(
                center=(self.ancho // 2, 51)
            )
        )

        # ===================================
        # INDICADOR DE PUNTERIA
        # ===================================

        indice = min(
            self.justa.rival_actual,
            len(self.configuracion_rivales) - 1
        )

        config = self.configuracion_rivales[indice]

        distancia = (
            self.rival.rect.centerx
            - self.rhaegar.rect.centerx
        )

        impacto_posible = self.evaluar_impacto()

        datos_lanza = self.fuente.render(
            f"Lanza: {self.altura_lanza} | "
            f"Objetivo: {config['altura']}",
            True,
            self.blanco
        )

        # Determinar el mensaje correspondiente
        color_mensaje = self.blanco

        if self.torneo_completado:

            mensaje = "¡CAMPEÓN DE HARRENHAL!"
            color_mensaje = self.dorado

        elif self.justa.resultado == "victoria":

            mensaje = "¡Victoria! Pulsa R para continuar"
            color_mensaje = self.verde

        elif self.justa.resultado == "derrota":

            mensaje = "Derrota - Pulsa R para repetir"
            color_mensaje = self.rojo

        elif self.justa.resultado == "empate":

            mensaje = "Empate - Pulsa R para repetir"
            color_mensaje = self.dorado

        elif self.pasada_terminada:

            mensaje = "Pulsa R para la siguiente pasada"

        elif self.ataque_realizado:

            mensaje = (
                f"{self.mensaje_ataque} "
                f"| +{self.puntos_ataque}"
            )

            color_mensaje = (
                self.verde
                if self.puntos_ataque > 0
                else self.rojo
            )

        elif not self.pasada_iniciada:

            mensaje = "ESPACIO - Iniciar pasada"

        elif impacto_posible == 3:

            mensaje = "¡IMPACTO PERFECTO DISPONIBLE!"
            color_mensaje = self.verde

        elif impacto_posible == 1:

            mensaje = "¡ATACA AHORA!"
            color_mensaje = self.dorado


        else:

            mensaje = "Espera el momento adecuado"

        texto_mensaje = self.fuente_mensaje.render(
            mensaje,
            True,
            color_mensaje
        )

        # Panel adaptable al contenido
        ancho_panel = max(
            300,
            datos_lanza.get_width() + 40,
            texto_mensaje.get_width() + 40
        )

        panel_punteria = pygame.Rect(
            0, 82, ancho_panel, 62
        )

        panel_punteria.centerx = self.ancho // 2

        self.dibujar_panel(
            pantalla,
            panel_punteria
        )

        pantalla.blit(
            datos_lanza,
            datos_lanza.get_rect(
                center=(
                    self.ancho // 2,
                    panel_punteria.y + 17
                )
            )
        )

        pantalla.blit(
            texto_mensaje,
            texto_mensaje.get_rect(
                center=(
                    self.ancho // 2,
                    panel_punteria.y + 42
                )
            )
        )