import os
import itertools
import pygame


class Enemy:
    """
    Enemigo configurable. Si aún no existe su arte, muestra una etiqueta
    textual de recurso pendiente; nunca dibuja soldados geométricos.
    """

    _ids = itertools.count(1)

    def __init__(
        self, x, suelo_y, nombre, casa="Realistas",
        sprite_key="soldado_realista", vida=55, danio=10,
        velocidad=95, alcance=105, enfriamiento=1.45,
        jefe=False
    ):
        self.identificador = next(self._ids)
        self.nombre = nombre
        self.casa = casa
        self.sprite_key = sprite_key
        self.jefe = bool(jefe)

        self.vida_maxima = int(vida)
        self.vida = int(vida)
        self.danio = int(danio)
        self.velocidad = float(velocidad)
        self.alcance = int(alcance)
        self.enfriamiento_maximo = float(enfriamiento)
        self.enfriamiento = 0.65

        self.ancho = 82 if self.jefe else 64
        self.alto = 155 if self.jefe else 140
        self.rect = pygame.Rect(
            int(x), int(suelo_y - self.alto), self.ancho, self.alto
        )
        self.suelo_y = int(suelo_y)
        self.direccion = -1
        self.estado = "idle"
        self.tiempo_estado = 0.0
        self.tiempo_muerte = 0.0
        self.tiempo_ataque = 0.0
        self.duracion_muerte = 0.85
        self.ataque_resuelto = False
        self.muerto = False
        self.frame = 0
        self.tiempo_frame = 0.0
        self.distancia_caminada = 0.0

        self.animaciones = self._cargar_sprites()
        self.fuente = pygame.font.SysFont("Arial", 13, bold=True)

    def _cargar_sprites(self):
        base = f"assets/characters/enemies/{self.sprite_key}/"
        pasos = [base + "walk/walk_01.png", base + "walk/walk_02.png"]
        # Intercalar las poses de paso y de transición del soldado.
        if self.sprite_key == "soldado_realista":
            ciclo = [base + f"walk/walk_{i:02d}.png" for i in (1, 3, 2, 4)]
            if all(os.path.isfile(ruta) for ruta in ciclo):
                pasos = ciclo
        estructura = {
            "idle": [base + "idle/idle_01.png"],
            "walk": pasos,
            "attack": [base + "attack/attack_01.png"],
            "hurt": [base + "hurt/hurt_01.png"],
            "death": [base + "death/death_01.png"],
        }
        resultado = {}
        alto = 220 if self.jefe else 190
        ancho = int(alto * 0.75)

        for estado, rutas in estructura.items():
            frames = []
            for ruta in rutas:
                if not os.path.isfile(ruta):
                    continue
                try:
                    imagen = pygame.image.load(ruta).convert_alpha()
                    imagen = pygame.transform.smoothscale(imagen, (ancho, alto))
                    frames.append(imagen)
                except (pygame.error, OSError):
                    continue
            resultado[estado] = frames

        # Igualar altura visible y apoyo de los pasos al fotograma de reposo.
        if self.sprite_key == "soldado_realista" and resultado.get("idle"):
            referencia = resultado["idle"][0].get_bounding_rect(min_alpha=24)
            alineados = []
            for imagen in resultado.get("walk", []):
                limites = imagen.get_bounding_rect(min_alpha=24)
                if not limites.width or not limites.height:
                    alineados.append(imagen)
                    continue
                escala = min(referencia.height / limites.height,
                             (ancho - 2) / limites.width)
                figura = pygame.transform.smoothscale(imagen.subsurface(limites), (
                    max(1, round(limites.width * escala)),
                    max(1, round(limites.height * escala))
                ))
                lienzo = pygame.Surface((ancho, alto), pygame.SRCALPHA)
                lienzo.blit(figura, ((ancho - figura.get_width()) // 2,
                                     referencia.bottom - figura.get_height()))
                alineados.append(lienzo)
            resultado["walk"] = alineados

        return resultado

    @property
    def visual_disponible(self):
        return any(self.animaciones.values())

    def recibir_danio(self, cantidad):
        if self.muerto:
            return

        self.vida = max(0, self.vida - max(1, int(cantidad)))

        self.frame = 0
        self.tiempo_frame = 0.0
        self.tiempo_ataque = 0.0

        if self.vida <= 0:
            self.muerto = True
            self.estado = "death"
            self.tiempo_muerte = 0.0
        else:
            self.estado = "hurt"
            self.tiempo_estado = 0.24

    
    def actualizar(self, dt, objetivo):
        """IA: perseguir, preparar ataques, golpear y recuperarse."""

        def cambiar_estado(nuevo_estado):
            if self.estado != nuevo_estado:
                self.estado = nuevo_estado
                self.frame = 0
                self.tiempo_frame = 0.0

        def avanzar_animacion(repetir=True):
            frames = self.animaciones.get(self.estado, [])

            if len(frames) <= 1:
                self.frame = 0
                return

            self.tiempo_frame += dt

            intervalo = (
                0.12 if self.estado == "walk"
                and self.sprite_key == "soldado_realista"
                and len(frames) == 4 else 0.16
            )
            while self.tiempo_frame >= intervalo:
                self.tiempo_frame -= intervalo

                if repetir:
                    self.frame = (self.frame + 1) % len(frames)
                else:
                    self.frame = min(self.frame + 1, len(frames) - 1)

        # 1. Animación de muerte
        if self.muerto:
            self.tiempo_muerte += dt
            avanzar_animacion(repetir=False)
            return 0

        # 2. Actualizar enfriamiento
        self.enfriamiento = max(0.0, self.enfriamiento - dt)

        # 3. Orientarse hacia Robert
        distancia = objetivo.centerx - self.rect.centerx
        self.direccion = 1 if distancia > 0 else -1

        alineado_vertical = (
            objetivo.bottom > self.rect.top + 15
            and objetivo.top < self.rect.bottom - 15
        )

        # 4. Reaccionar al recibir daño
        if self.estado == "hurt":
            self.tiempo_estado -= dt
            avanzar_animacion(repetir=False)

            if self.tiempo_estado <= 0:
                cambiar_estado("idle")

            return 0

        # 5. Ejecutar ataque iniciado
        if self.estado == "attack":
            self.tiempo_ataque += dt
            avanzar_animacion(repetir=True)

            # Ventana de impacto: el enemigo prepara el golpe
            # antes de que pueda causar daño.
            if (
                not self.ataque_resuelto
                and self.tiempo_ataque >= 0.30
            ):
                self.ataque_resuelto = True

                if (
                    abs(distancia) <= self.alcance + 16
                    and alineado_vertical
                ):
                    return self.danio

            # Finalizar ataque y comenzar recuperación
            if self.tiempo_ataque >= 0.70:
                cambiar_estado("idle")
                self.tiempo_ataque = 0.0

            return 0

        # 6. Perseguir al jugador
        if not alineado_vertical:
            cambiar_estado("idle")
            return 0

        if abs(distancia) > self.alcance:
            cambiar_estado("walk")

            paso = round(self.velocidad * self.direccion * dt)
            anterior = self.rect.x
            self.rect.x += paso
            self.distancia_caminada += abs(self.rect.x - anterior)
            frames = self.animaciones.get("walk", [])
            if frames:
                self.frame = int(self.distancia_caminada / 16.0) % len(frames)
            else:
                self.frame = 0

        # 7. Iniciar ataque cuando esté suficientemente cerca
        elif self.enfriamiento <= 0:
            cambiar_estado("attack")

            self.tiempo_ataque = 0.0
            self.ataque_resuelto = False
            self.enfriamiento = self.enfriamiento_maximo

        # 8. Esperar mientras se recupera
        else:
            cambiar_estado("idle")
            avanzar_animacion(repetir=True)

        return 0


    def dibujar(self, pantalla, camara_x):
        x = int(self.rect.centerx - camara_x)

        frames = self.animaciones.get(self.estado, [])
        if not frames and self.estado != "death":
            frames = self.animaciones.get("idle", [])
        if not frames and self.muerto:
            frames = self.animaciones.get("death", [])

        if frames:
            imagen = frames[min(self.frame, len(frames) - 1)]
            if self.direccion < 0:
                imagen = pygame.transform.flip(imagen, True, False)
            destino = imagen.get_rect(midbottom=(x, self.suelo_y))
            pantalla.blit(imagen, destino)
        elif not self.muerto:
            etiqueta = f"{self.nombre} · sprite pendiente"
            texto = self.fuente.render(etiqueta, True, (245, 225, 190))
            pantalla.blit(
                texto, (x - texto.get_width() // 2, self.suelo_y - self.alto - 22)
            )

        if self.vida < self.vida_maxima and not self.muerto:
            ancho = 76 if self.jefe else 58
            x_barra = x - ancho // 2
            y_barra = self.suelo_y - self.alto - 8
            pygame.draw.rect(pantalla, (55, 28, 28), (x_barra, y_barra, ancho, 5))
            pygame.draw.rect(
                pantalla, (175, 55, 48),
                (x_barra, y_barra, int(ancho * self.vida / self.vida_maxima), 5)
            )
