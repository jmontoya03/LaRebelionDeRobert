from pathlib import Path
import pygame

from src.entities.enemy import Enemy


class CapitanRealista(Enemy):
    ESTADOS = (
        "idle",
        "walk",
        "block",
        "prepare",
        "prepare_heavy",
        "attack",
        "attack_heavy",
        "recover",
        "hurt",
        "death"
    )

    def __init__(self, suelo_y, **datos):
        super().__init__(
            suelo_y=suelo_y,
            **datos
        )

        self.reloj = 0.0
        self.turno = 0

        self.fuerte = False
        self.contraataque = False

        self.duracion_muerte = 1.0

    def _cargar_sprites(self):
        base = (
            Path("assets/characters/enemies")
            / self.sprite_key
        )

        resultado = {}

        for estado in self.ESTADOS:
            rutas = (
                base / estado
            ).glob(f"{estado}_*.png")

            rutas = [
                ruta
                for ruta in rutas
                if ruta.stem.split("_")[-1].isdigit()
            ]

            rutas.sort(
                key=lambda ruta: int(
                    ruta.stem.split("_")[-1]
                )
            )

            resultado[estado] = []

            for ruta in rutas:
                imagen = pygame.image.load(
                    str(ruta)
                ).convert_alpha()

                imagen = pygame.transform.smoothscale(
                    imagen,
                    (165, 220)
                )

                resultado[estado].append(imagen)

        return resultado

    def _estado(self, nuevo):
        self.estado = nuevo
        self.reloj = 0.0
        self.frame = 0
        self.ataque_resuelto = False

    def recibir_danio(
        self,
        cantidad,
        atacante_x=None,
        fuerte=False
    ):
        if self.muerto:
            return

        frontal = (
            atacante_x is None
            or (
                atacante_x - self.rect.centerx
            ) * self.direccion >= 0
        )

        bloqueo = (
            self.estado == "block"
            and frontal
        )

        if bloqueo and not fuerte:
            # Un golpe normal bloqueado provoca contraataque.
            danio = max(
                1,
                round(cantidad * 0.25)
            )

            self.vida = max(
                0,
                self.vida - danio
            )

            self.contraataque = True
            self.fuerte = False

            self._estado("prepare")

        else:
            # El golpe fuerte rompe el bloqueo.
            self.vida = max(
                0,
                self.vida - max(1, int(cantidad))
            )

            if self.estado not in (
                "attack",
                "attack_heavy",
                "recover"
            ):
                self._estado("hurt")

        if self.vida == 0:
            self.muerto = True
            self.tiempo_muerte = 0.0

            self._estado("death")

    def actualizar(self, dt, objetivo):
        self.reloj += dt

        frames = self.animaciones.get(
            self.estado,
            []
        )

        if frames:
            numero = int(self.reloj / 0.12)

            if self.estado in (
                "idle",
                "walk",
                "block"
            ):
                self.frame = numero % len(frames)

            else:
                self.frame = min(
                    numero,
                    len(frames) - 1
                )

        if self.muerto:
            self.tiempo_muerte += dt
            return 0

        distancia = (
            objetivo.centerx
            - self.rect.centerx
        )

        alineado = (
            objetivo.bottom > self.rect.top + 15
            and objetivo.top < self.rect.bottom - 15
        )

        if self.estado in ("idle", "walk"):
            self.direccion = (
                1 if distancia >= 0 else -1
            )

            if not alineado:
                return 0

            if abs(distancia) > self.alcance:
                self.rect.x += round(
                    self.velocidad
                    * self.direccion
                    * dt
                )

                if self.estado != "walk":
                    self._estado("walk")

            else:
                self.turno += 1

                self.fuerte = (
                    self.turno % 3 == 0
                )

                self.contraataque = False

                if self.turno % 3 == 1:
                    self._estado("block")

                elif self.fuerte:
                    self._estado("prepare_heavy")

                else:
                    self._estado("prepare")

        elif self.estado == "block":
            if self.reloj >= 0.85:
                self.fuerte = False
                self.contraataque = False

                self._estado("prepare")

        elif self.estado in (
            "prepare",
            "prepare_heavy"
        ):
            if self.contraataque:
                espera = 0.25

            elif self.fuerte:
                espera = 0.85

            else:
                espera = 0.50

            if self.reloj >= espera:
                self._estado(
                    "attack_heavy"
                    if self.fuerte
                    else "attack"
                )

        elif self.estado in (
            "attack",
            "attack_heavy"
        ):
            if (
                not self.ataque_resuelto
                and self.reloj >= 0.12
            ):
                self.ataque_resuelto = True

                frontal = (
                    distancia * self.direccion >= 0
                )

                if (
                    frontal
                    and alineado
                    and abs(distancia) <= self.alcance + 18
                ):
                    if self.fuerte:
                        return round(
                            self.danio * 1.35
                        )

                    return self.danio

            if self.reloj >= 0.40:
                self._estado("recover")

        elif self.estado == "recover":
            recuperacion = (
                1.4 if self.fuerte else 1.0
            )

            if self.reloj >= recuperacion:
                self._estado("idle")

        elif self.estado == "hurt":
            if self.reloj >= 0.35:
                self._estado("recover")

        return 0