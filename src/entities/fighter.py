import os
import pygame

from src.systems.combat import CombatSystem
from src.systems.audio import audio


class Fighter:
    """
    Clase base reutilizable para personajes de combate.
    Las animaciones faltantes se admiten sin detener el juego.
    """

    DURACIONES = {
        "idle": 0.24, "walk": 0.10, "jump": 0.12, "fall": 0.12,
        "attack_normal": 0.12, "attack_heavy": 0.19,
        "block": 0.13, "hurt": 0.14, "death": 0.18, "victory": 0.20
    }

    ESTADOS_BLOQUEADOS = ("attack_normal", "attack_heavy", "hurt", "death", "victory")

    def __init__(
        self, x, suelo_y, ancho_mundo, animaciones,
        nombre="Combatiente", tamano_sprite=(180, 240),
        vida=100, velocidad=245
    ):
        self.nombre = nombre
        self.suelo_y = int(suelo_y)
        self.ancho_mundo = int(ancho_mundo)
        self.tamano_sprite = tamano_sprite
        self.vida_maxima = int(vida)
        self.vida = int(vida)
        self.velocidad = float(velocidad)

        self.rect = pygame.Rect(int(x), self.suelo_y - 145, 72, 145)
        self.direccion = 1
        self.velocidad_y = 0.0
        self.gravedad = 1450.0
        self.velocidad_salto = -570.0
        self.en_suelo = True

        self.animaciones = self._cargar_animaciones(animaciones)
        self.estado = "idle"
        self.indice_frame = 0
        self.tiempo_frame = 0.0
        self.animacion_terminada = False

        self.bloqueando = False
        self.invulnerabilidad = 0.0
        self.duracion_invulnerabilidad = 0.55
        self.danio_actual = CombatSystem.DANIO_NORMAL
        self.identificador = id(self)
        self._objetivos_golpeados = set()

    def _cargar_animaciones(self, rutas_por_estado):
        resultado = {}
        for estado, rutas in rutas_por_estado.items():
            frames = []
            for ruta in rutas:
                if not ruta or not os.path.isfile(ruta):
                    continue
                try:
                    imagen = pygame.image.load(ruta).convert_alpha()
                    imagen = pygame.transform.smoothscale(
                        imagen, self.tamano_sprite
                    )
                    frames.append(imagen)
                except (pygame.error, OSError):
                    continue
            resultado[estado] = frames

        base = resultado.get("idle") or []
        if not base:
            for frames in resultado.values():
                if frames:
                    base = frames
                    break

        for estado in ("idle", "walk", "jump", "fall", "attack_normal",
                       "attack_heavy", "block", "hurt", "death", "victory"):
            if not resultado.get(estado) and base:
                resultado[estado] = [base[0]]
            elif estado not in resultado:
                resultado[estado] = list(base[:1])

        return resultado

    def _cambiar_estado(self, estado):
        if estado not in self.animaciones or self.estado == estado:
            return
        self.estado = estado
        self.indice_frame = 0
        self.tiempo_frame = 0.0
        self.animacion_terminada = False

    def mover(self, direccion, dt):
        if self.estado in self.ESTADOS_BLOQUEADOS or self.bloqueando:
            return
        if direccion == 0:
            if self.en_suelo and self.estado == "walk":
                self._cambiar_estado("idle")
            return

        self.direccion = 1 if direccion > 0 else -1
        self.rect.x += round(self.velocidad * self.direccion * dt)
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(self.ancho_mundo, self.rect.right)

        if self.en_suelo:
            self._cambiar_estado("walk")

    def saltar(self):
        if self.en_suelo and self.estado not in self.ESTADOS_BLOQUEADOS:
            self.velocidad_y = self.velocidad_salto
            self.en_suelo = False
            self._cambiar_estado("jump")

    def establecer_bloqueo(self, activo):
        self.bloqueando = bool(activo)
        if self.estado in self.ESTADOS_BLOQUEADOS:
            return
        if self.bloqueando and self.en_suelo:
            self._cambiar_estado("block")
        elif not self.bloqueando and self.estado == "block":
            self._cambiar_estado("idle")

    def iniciar_ataque(self, fuerte=False):
        if self.estado in self.ESTADOS_BLOQUEADOS or self.bloqueando:
            return False
        estado = "attack_heavy" if fuerte else "attack_normal"
        self.danio_actual = (
            CombatSystem.DANIO_FUERTE if fuerte
            else CombatSystem.DANIO_NORMAL
        )
        self._objetivos_golpeados.clear()
        self._cambiar_estado(estado)
        return True

    def obtener_hitbox_ataque(self):
        if self.estado not in ("attack_normal", "attack_heavy"):
            return None
        frames = self.animaciones[self.estado]
        if not frames:
            return None
        # El impacto ocurre en el fotograma central/final de anticipación.
        if self.estado == "attack_normal":
            activos = {max(0, len(frames) // 2)}
        else:
            activos = {max(0, len(frames) // 2), max(0, len(frames) - 1)}
        if self.indice_frame not in activos:
            return None
        ancho = 155 if self.estado == "attack_heavy" else 135
        return CombatSystem.crear_hitbox(self.rect, self.direccion, ancho=ancho)

    def ya_golpeo(self, identificador):
        return identificador in self._objetivos_golpeados

    def registrar_golpe(self, identificador):
        if identificador not in self._objetivos_golpeados:
            arma = "martillo" if self.nombre.lower().startswith("robert") else "espada"
            audio.reproducir(arma)
        self._objetivos_golpeados.add(identificador)

    def iniciar_victoria(self):
        if self.vida > 0:
            self.bloqueando = False
            self._cambiar_estado("victory")

    def recibir_danio(self, cantidad, atacante_x=None):
        if self.vida <= 0 or self.invulnerabilidad > 0:
            return 0

        frontal = True
        if atacante_x is not None:
            frontal = (
                (self.direccion > 0 and atacante_x >= self.rect.centerx)
                or (self.direccion < 0 and atacante_x <= self.rect.centerx)
            )

        danio = CombatSystem.calcular_danio(
            cantidad, self.bloqueando, frontal
        )
        self.vida = max(0, self.vida - danio)
        if danio > 0 and self.nombre.lower().startswith("robert"):
            audio.reproducir("espada")
        self.invulnerabilidad = self.duracion_invulnerabilidad

        if self.vida <= 0:
            self.bloqueando = False
            self._cambiar_estado("death")
        elif not (self.bloqueando and frontal):
            self._cambiar_estado("hurt")
        return danio

    def actualizar(self, dt):
        self.invulnerabilidad = max(0.0, self.invulnerabilidad - dt)

        if not self.en_suelo:
            self.velocidad_y += self.gravedad * dt
            self.rect.y += round(self.velocidad_y * dt)
            if self.velocidad_y < 0:
                if self.estado not in self.ESTADOS_BLOQUEADOS:
                    self._cambiar_estado("jump")
            else:
                if self.estado not in self.ESTADOS_BLOQUEADOS:
                    self._cambiar_estado("fall")

            if self.rect.bottom >= self.suelo_y:
                self.rect.bottom = self.suelo_y
                self.velocidad_y = 0
                self.en_suelo = True
                if self.estado in ("jump", "fall"):
                    self._cambiar_estado("idle")

        frames = self.animaciones.get(self.estado, [])
        if len(frames) <= 1 or self.animacion_terminada:
            return

        self.tiempo_frame += dt
        intervalo = self.DURACIONES.get(self.estado, 0.14)

        while self.tiempo_frame >= intervalo:
            self.tiempo_frame -= intervalo

            if self.estado in ("walk", "block"):
                self.indice_frame = (self.indice_frame + 1) % len(frames)
                continue

            if self.indice_frame < len(frames) - 1:
                self.indice_frame += 1
            else:
                self.animacion_terminada = True
                if self.estado in ("attack_normal", "attack_heavy", "hurt"):
                    self.bloqueando = False if self.estado == "hurt" else self.bloqueando
                    self._cambiar_estado(
                        "block" if self.bloqueando and self.en_suelo else
                        "idle" if self.en_suelo else "fall"
                    )
                break

    def dibujar(self, pantalla, camara_x=0):
        frames = self.animaciones.get(self.estado, [])
        if not frames:
            return

        imagen = frames[min(self.indice_frame, len(frames) - 1)]
        if self.direccion < 0:
            imagen = pygame.transform.flip(imagen, True, False)

        if self.invulnerabilidad > 0 and int(self.invulnerabilidad * 20) % 2 == 0:
            imagen = imagen.copy()
            imagen.set_alpha(145)

        destino = imagen.get_rect(
            midbottom=(int(self.rect.centerx - camara_x), self.rect.bottom)
        )
        pantalla.blit(imagen, destino)

    @property
    def esta_vivo(self):
        return self.vida > 0
