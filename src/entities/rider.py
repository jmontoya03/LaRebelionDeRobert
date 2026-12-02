import pygame
import math
from pathlib import Path

class Rider:

    def __init__(self, nombre, x, y, direccion):

        self.nombre = nombre

        # Posicion horizontal con precision decimal
        self.x = float(x)
        self.y = y

        # Direccion: 1 derecha, -1 izquierda
        self.direccion = direccion

        # Velocidad del caballo
        self.velocidad = 180

        # Estado del movimiento
        self.moviendo = False

        # Rectangulo provisional del jinete y caballo
        self.rect = pygame.Rect(
            int(x), y, 100, 70
        )

        # Recursos graficos del caballero
        self.sprite = None
        self.sprite_caballo = None
        self.sprite_caida = None
        self.origen_caida = None

        self.cambiar_caballero(nombre)

    def cambiar_caballero(self, nombre):

        self.nombre = nombre

        self.sprite = None
        self.sprite_caballo = None
        self.sprite_caida = None
        self.origen_caida = None

        self.sprite_reposo = None
        self.fotogramas_movimiento = []
        self.tiempo_animacion = 0.0
        self.indice_fotograma = 0
        self.fps_animacion = 10.0

        carpetas = {
            "Rhaegar Targaryen": "rhaegar",
            "Yohn Royce": "yohn_royce",
            "Arthur Dayne": "arthur_dayne",
            "Barristan Selmy": "barristan_selmy"
        }


        carpeta = carpetas.get(nombre)

        if carpeta is None:
            return

        ruta = f"assets/characters/{carpeta}/mounted"

        self.sprite = self.cargar_sprite(
            f"{ruta}/idle_01.png",
            (200, 150)
        )


        self.sprite_reposo = self.sprite
        # Rhaegar dispone de cuatro fases; los rivales, de seis.
        # Una carpeta ausente conserva el sprite de reposo.
        archivos = sorted((Path(ruta) / "walk").glob("walk_*.png"))
        if nombre == "Rhaegar Targaryen":
            for archivo in archivos:
                try:
                    self.fotogramas_movimiento.append(
                        self.cargar_sprite(str(archivo), (200, 150))
                    )
                except (pygame.error, OSError):
                    continue
        else:
            self.fotogramas_movimiento = self.cargar_movimiento(
                archivos, carpeta
            )

        if nombre != "Rhaegar Targaryen":

            self.sprite_caballo = self.cargar_sprite(
                f"{ruta}/caballo.png",
                (170, 128)
            )

            self.sprite_caida = self.cargar_sprite(
                f"{ruta}/caida.png",
                (78, 104)
            )

    def cargar_movimiento(self, archivos, carpeta):
        imagenes = []
        limites = None
        for archivo in archivos:
            try:
                imagen = pygame.image.load(str(archivo)).convert_alpha()
            except (pygame.error, OSError):
                continue
            # Royce y Selmy proceden de celdas cuadradas exportadas a 4:3.
            # Restaurar su proporcion antes de ajustar la escala del juego.
            if carpeta in ("yohn_royce", "barristan_selmy"):
                imagen = pygame.transform.smoothscale(
                    imagen,
                    (round(imagen.get_width() * 0.75), imagen.get_height())
                )
            area = imagen.get_bounding_rect(min_alpha=100)
            if area.width == 0 or area.height == 0:
                continue
            limites = area if limites is None else limites.union(area)
            imagenes.append(imagen)
        if not imagenes:
            return []

        # Un solo encuadre para toda la secuencia: no reajustar cada pose.
        escala = min(200 / limites.width, 150 / limites.height)
        medidas = (
            max(1, round(limites.width * escala)),
            max(1, round(limites.height * escala))
        )
        resultado = []
        for imagen in imagenes:
            recorte = pygame.Surface(limites.size, pygame.SRCALPHA)
            recorte.blit(imagen, (-limites.x, -limites.y))
            figura = pygame.transform.smoothscale(recorte, medidas)
            lienzo = pygame.Surface((200, 150), pygame.SRCALPHA)
            lienzo.blit(figura, figura.get_rect(midbottom=(100, 150)))
            if self.direccion == -1:
                lienzo = pygame.transform.flip(lienzo, True, False)
            resultado.append(lienzo)
        return resultado

    def cargar_sprite(self, ruta, medidas):

        imagen = pygame.image.load(
            ruta
        ).convert_alpha()

        imagen = pygame.transform.smoothscale(
            imagen,
            medidas
        )

        if self.direccion == -1:
            imagen = pygame.transform.flip(
                imagen, True, False
            )

        return imagen

    def iniciar_movimiento(self):

        self.moviendo = True
        self.tiempo_animacion = 0.0
        self.indice_fotograma = 0
        if self.fotogramas_movimiento:
            self.sprite = self.fotogramas_movimiento[0]

    def detener(self):

        self.moviendo = False
        self.sprite = self.sprite_reposo
        self.tiempo_animacion = 0.0
        self.indice_fotograma = 0

    def actualizar(self, dt):

        if not self.moviendo:
            return

        if self.fotogramas_movimiento:
            cantidad = len(self.fotogramas_movimiento)
            self.tiempo_animacion = (
                self.tiempo_animacion + max(0.0, dt)
            ) % (cantidad / self.fps_animacion)
            self.indice_fotograma = int(
                self.tiempo_animacion * self.fps_animacion
            ) % cantidad
            self.sprite = self.fotogramas_movimiento[self.indice_fotograma]

        # Avanzar segun la direccion
        self.x += (
            self.velocidad
            * self.direccion
            * dt
        )

        # Actualizar rectangulo de colision
        self.rect.x = round(self.x)

    def obtener_posicion_sprite(self):

        return self.sprite.get_rect(
            midbottom=self.rect.midbottom
        )

    def obtener_posicion_mano(self):

        if self.sprite is None:
            return pygame.Vector2(
                self.rect.centerx + 15 * self.direccion,
                self.rect.y - 25
            )

        posicion = self.obtener_posicion_sprite()

        # Coordenadas de la mano dentro del sprite
        mano_x = 114
        mano_y = 53

        # Adaptar el anclaje a la direccion
        if self.direccion == -1:
            mano_x = self.sprite.get_width() - 1 - mano_x

        return pygame.Vector2(
            posicion.x + mano_x,
            posicion.y + mano_y
        )

    def obtener_hitboxes(self):

        # Referencias provisionales para rivales
        # que todavia no tienen sprites
        if self.sprite is None:

            return {
                "cabeza": pygame.Rect(
                    self.rect.centerx - 15,
                    self.rect.y - 45,
                    30, 25
                ),
                "torso": pygame.Rect(
                    self.rect.centerx - 18,
                    self.rect.y - 20,
                    36, 30
                ),
                "caballo": self.rect.copy()
            }

        posicion = self.obtener_posicion_sprite()

        # Hitboxes locales para sprites de 200 x 150
        configuraciones = {

            "Rhaegar Targaryen": {
                "cabeza": (75, 4, 38, 28),
                "torso": (76, 32, 40, 42),
                "caballo": (30, 65, 135, 83)
            },

            "Yohn Royce": {
                "cabeza": (67, 2, 25, 22),
                "torso": (59, 24, 38, 40),
                "caballo": (22, 62, 133, 86)
            },

            "Arthur Dayne": {
                "cabeza": (66, 5, 21, 18),
                "torso": (62, 23, 28, 40),
                "caballo": (12, 60, 140, 90)
            },

            "Barristan Selmy": {
                "cabeza": (62, 6, 20, 18),
                "torso": (59, 24, 29, 40),
                "caballo": (8, 58, 145, 92)
            }
        }

        datos = configuraciones.get(
            self.nombre,
            configuraciones["Yohn Royce"]
        )

        hitboxes = {}

        for nombre, medidas in datos.items():

            x, y, ancho, alto = medidas

            # Invertir la hitbox junto con el sprite
            if self.direccion == -1:
                x = self.sprite.get_width() - x - ancho

            hitboxes[nombre] = pygame.Rect(
                posicion.x + x,
                posicion.y + y,
                ancho,
                alto
            )

        return hitboxes

    def iniciar_caida(self):

        # Guardar la posicion inicial del jinete
        self.origen_caida = pygame.Vector2(
            self.rect.centerx - 25 * self.direccion,
            self.rect.bottom - 95
        )

    def dibujar_caida(self, pantalla, progreso):

        p = max(0.0, min(1.0, progreso))

        # Dibujar el caballo sin jinete
        caballo_rect = self.sprite_caballo.get_rect(
            midbottom=(
                self.rect.centerx - 14 * self.direccion,
                self.rect.bottom
            )
        )

        pantalla.blit(
            self.sprite_caballo,
            caballo_rect
        )

        # Recuperar el punto inicial del derribo
        if self.origen_caida is None:
            self.iniciar_caida()

        # Rotacion personalizada segun el caballero
        angulos_caida = {
            "Yohn Royce": 90,
            "Arthur Dayne": 35,
            "Barristan Selmy": 45
        }

        angulo_maximo = angulos_caida.get(
            self.nombre, 90
        )

        figura = pygame.transform.rotate(
            self.sprite_caida,
            angulo_maximo * self.direccion * p
        )

        # Desplazamiento horizontal
        x = (
            self.origen_caida.x
            - self.direccion * 85 * p
        )

        # Calcular altura final sobre la arena
        suelo = self.rect.bottom

        y_final = (
            suelo - figura.get_height() / 2
        )

        # Trayectoria curva de la caida
        y = (
            self.origen_caida.y * (1 - p)
            + y_final * p
            - 28 * math.sin(math.pi * p)
        )

        posicion = figura.get_rect(
            center=(round(x), round(y))
        )

        # Impedir que el jinete atraviese el suelo
        posicion.bottom = min(
            posicion.bottom,
            suelo
        )

        pantalla.blit(figura, posicion)


    def dibujar(self, pantalla, color, caida=0.0):

        # Dibujar la animacion de derribo
        if (
            caida > 0
            and self.sprite_caballo is not None
            and self.sprite_caida is not None
        ):
            self.dibujar_caida(pantalla, caida)
            return

        # Dibujar al caballero montado
        if self.sprite is not None and caida == 0:

            posicion = self.obtener_posicion_sprite()

            pantalla.blit(
                self.sprite,
                posicion
            )

            return


        # Representacion provisional del jinete
        jinete = pygame.Rect(
            self.rect.centerx - 15,
            self.rect.y - 45,
            30,
            50
        )

        if caida == 0:
            # Jinete montado normalmente
            pygame.draw.rect(
                pantalla,
                (160, 160, 170),
                jinete
            )

        else:
            # Crear una figura provisional del jinete
            figura = pygame.Surface((30, 50), pygame.SRCALPHA)
            figura.fill((160, 160, 170))

            # Girar progresivamente al caballero
            angulo = -90 * caida

            figura_girada = pygame.transform.rotate(
                figura,
                angulo
            )

            # Desplazarse hacia atras y hacia el suelo
            centro_x = self.rect.centerx + int(65 * caida)
            centro_y = self.rect.y - 20 + int(85 * caida)

            posicion = figura_girada.get_rect(
                center=(centro_x, centro_y)
            )

            pantalla.blit(figura_girada, posicion)


    def reiniciar(self, x, y):

        self.x = float(x)
        self.y = y

        self.rect.topleft = (int(x), y)

        self.detener()
        self.origen_caida = None
