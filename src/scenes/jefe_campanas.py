from pathlib import Path
import pygame

from src.data import capitulo3_config as config
from src.entities.capitan_realista import CapitanRealista
from src.scenes.septo_piedra import SeptoPiedraScene


class JefeCampanasScene(SeptoPiedraScene):
    FONDO_CLAVE = "plaza"

    def __init__(self, ancho, alto, vida_inicial=100):
        self.vida_inicial = max(
            1,
            min(100, int(vida_inicial))
        )

        base = Path(
            "assets/characters/connington/retreat"
        )

        rutas = [
            ruta
            for ruta in base.glob("retreat_*.png")
            if ruta.stem.split("_")[-1].isdigit()
        ]

        rutas.sort(
            key=lambda ruta: int(
                ruta.stem.split("_")[-1]
            )
        )

        self.frames_retirada = []

        for ruta in rutas:
            try:
                imagen = pygame.image.load(str(ruta)).convert_alpha()
                imagen = pygame.transform.smoothscale(imagen, (150, 200))
                self.frames_retirada.append(imagen)
            except (pygame.error, OSError):
                continue

        super().__init__(ancho, alto)

    def reiniciar(self):
        super().reiniciar()

        # Mantiene la vida con la que Robert llegó al jefe.
        self.robert.vida = self.vida_inicial

        self.habitantes = []

        self.capitan = CapitanRealista(
            self.suelo_y,
            **config.JEFE_FINAL
        )

        self.enemigos = [self.capitan]
        self.patrulla_activa = True

        self.retirada = 0.0

        self._iniciar_dialogo([
            ("Capitán realista", "¡No daréis un paso más, Baratheon!"),
            ("Robert Baratheon", "Entonces tendré que abrirme camino.")
        ])

    def manejar_evento(self, evento):
        if self.estado == "retirada":
            if evento.type != pygame.KEYDOWN:
                return
            if evento.key == pygame.K_ESCAPE:
                self.solicita_salir = True
            elif (evento.key in (pygame.K_RETURN, pygame.K_SPACE)
                  and self.dialogo is not None):
                self._avanzar_dialogo()
            return
        super().manejar_evento(evento)

    def _aplicar_ataque_robert(self):
        hitbox = self.robert.obtener_hitbox_ataque()

        if hitbox is None or self.capitan.muerto:
            return

        if not hitbox.colliderect(self.capitan.rect):
            return

        if self.robert.ya_golpeo(
            self.capitan.identificador
        ):
            return

        self.capitan.recibir_danio(
            self.robert.danio_actual,
            self.robert.rect.centerx,
            self.robert.estado == "attack_heavy"
        )

        self.robert.registrar_golpe(
            self.capitan.identificador
        )

    def actualizar(self, dt):
        if self.terminada or self.solicita_salir:
            return

        if self.estado == "retirada":
            self.retirada += min(
                max(float(dt), 0.0),
                0.05
            )

            if self.retirada >= 3.0 and self.dialogo is None:
                self.estado = "completada"

            return

        super().actualizar(dt)

        if (
            self.estado == "jugando"
            and self.patrulla_derrotada
        ):
            self.patrulla_derrotada = False
            self.patrulla_activa = False

            self.tiempo_mensaje = 0.0
            self.estado = "retirada"
            self.retirada = 0.0
            self._iniciar_dialogo(config.DIALOGOS_CONNINGTON, "retirada")

    def _interactuar(self):
        self._mostrar_mensaje(
            "Usa K para romper su bloqueo frontal."
        )

    def _lista_objetivos(self):
        return "EL CAPITÁN REALISTA", ["Derrota al capitán de la guardia"], int(self.capitan.muerto)

    def _objetivo_actual(self):
        return (
            "Derrota al capitán. K rompe su bloqueo; "
            "ataca durante su recuperación."
        )

    def _dibujar_escenario(self, pantalla):
        self._dibujar_fondo(pantalla)

    def _dibujar_hud(self, pantalla):
        super()._dibujar_hud(pantalla)

        ancho = 300
        x = self.ancho - ancho - 20

        nombre = self.pequena.render(
            "CAPITÁN DE CONNINGTON",
            True,
            self.dorado
        )

        pantalla.blit(nombre, (x, 24))

        pygame.draw.rect(
            pantalla,
            (65, 35, 35),
            (x, 48, ancho, 12)
        )

        vida = round(
            ancho
            * self.capitan.vida
            / self.capitan.vida_maxima
        )

        pygame.draw.rect(
            pantalla,
            (180, 55, 48),
            (x, 48, vida, 12)
        )

        estados = {
            "block": "Bloquea: usa el ataque fuerte",
            "prepare": "Prepara un ataque",
            "prepare_heavy": "Prepara un golpe fuerte",
            "recover": "Se está recuperando"
        }

        texto = estados.get(
            self.capitan.estado,
            "Mantén la distancia y observa sus ataques"
        )

        pantalla.blit(
            self.pequena.render(
                texto,
                True,
                self.blanco
            ),
            (x, 72)
        )

    def dibujar(self, pantalla):
        if self.estado in (
            "retirada",
            "completada"
        ):
            self._dibujar_escenario(pantalla)

            x = int(
                self.ancho * 0.55
                + self.retirada * self.ancho * 0.25
            )

            if self.frames_retirada:
                indice = (
                    int(self.retirada / 0.12)
                    % len(self.frames_retirada)
                )

                imagen = self.frames_retirada[indice]

                pantalla.blit(
                    imagen,
                    imagen.get_rect(
                        midbottom=(x, self.suelo_y)
                    )
                )

            if self.dialogo is not None:
                nombre, texto = self.dialogo[self.indice_dialogo]
            else:
                nombre = "Narrador"
                texto = ("El capitán cae. Connington consigue "
                         "escapar con parte de sus hombres.")
            self._dibujar_dialogo(pantalla, nombre, texto)

            if self.estado == "completada":
                self._dibujar_overlay(
                    pantalla,
                    "CONNINGTON HA ESCAPADO",
                    "El capitán ha sido derrotado. "
                    "ENTER · Continuar"
                )

            return

        super().dibujar(pantalla)