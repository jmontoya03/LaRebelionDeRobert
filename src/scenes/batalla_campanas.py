import os
import pygame

from src.data import capitulo3_config as config
from src.entities.enemy import Enemy
from src.scenes.septo_piedra import SeptoPiedraScene


class GuardiaCampanas(Enemy):
    """Defensa frontal con ventanas de apertura; puede custodiar un puesto."""

    def __init__(self, *args, defensivo=False, mantener_puesto=False, **kwargs):
        super().__init__(*args, **kwargs)
        self.defensivo = defensivo
        self.mantener_puesto = mantener_puesto
        self.puesto_x = self.rect.centerx
        self.reloj_defensa = 0.0
        self.defensa_rota = 0.0

    @property
    def defendiendo(self):
        return (self.defensivo and not self.muerto
                and self.estado not in ("attack", "hurt", "death")
                and self.defensa_rota <= 0
                and self.reloj_defensa % 2.4 < 1.2)

    def recibir_impacto(self, cantidad, atacante_x, fuerte=False):
        frontal = (atacante_x - self.rect.centerx) * self.direccion >= 0
        if self.defendiendo and frontal:
            if fuerte:
                self.defensa_rota = 1.5
            else:
                cantidad = max(1, round(cantidad * 0.35))
        super().recibir_danio(cantidad)

    def actualizar(self, dt, objetivo):
        self.reloj_defensa += dt
        self.defensa_rota = max(0.0, self.defensa_rota - dt)
        if (self.mantener_puesto and not self.muerto
                and self.estado not in ("attack", "hurt")
                and abs(objetivo.centerx - self.puesto_x) > 320):
            self.enfriamiento = max(0.0, self.enfriamiento - dt)
            distancia = self.puesto_x - self.rect.centerx
            self.direccion = 1 if objetivo.centerx >= self.rect.centerx else -1
            self.estado = "idle"
            if abs(distancia) > 3:
                self.estado = "walk"
                paso = min(abs(distancia), self.velocidad * dt)
                self.rect.x += round(paso if distancia > 0 else -paso)
            return 0
        return super().actualizar(dt, objetivo)

    def dibujar(self, pantalla, camara_x):
        super().dibujar(pantalla, camara_x)


class EddardAliado:
    """Aliado automático que combate cerca de Robert."""

    def __init__(self, suelo_y, ancho_mundo):
        self.suelo_y = suelo_y
        self.ancho_mundo = ancho_mundo

        self.rect = pygame.Rect(
            80,
            suelo_y - 140,
            64,
            140
        )

        self.direccion = 1
        self.tiempo = 0.0
        self.espera = 0.0
        self.impacto = 0.0
        self.tiempo_golpe = 0.0

        self.objetivo = None
        self.caminando = False
        self.distancia_caminada = 0.0

        self.idle = self._cargar(
            "idle/idle_01.png"
        )

        self.attack = self._cargar("attack/attack_01.png")

        pasos = {
            i: self._cargar(f"walk/walk_{i:02d}.png")
            for i in range(1, 5)
        }
        orden = (1, 3, 2, 4) if all(pasos.values()) else (1, 2)
        self.walk = [pasos[i] for i in orden]

        self.walk = [
            imagen
            for imagen in self.walk
            if imagen is not None
        ]

        if self.idle is not None:
            referencia = self.idle.get_bounding_rect(min_alpha=24)
            alineados = []
            for imagen in self.walk:
                limites = imagen.get_bounding_rect(min_alpha=24)
                if not limites.width or not limites.height:
                    alineados.append(imagen)
                    continue
                escala = min(referencia.height / limites.height,
                             (imagen.get_width() - 2) / limites.width)
                figura = pygame.transform.smoothscale(imagen.subsurface(limites), (
                    max(1, round(limites.width * escala)),
                    max(1, round(limites.height * escala))
                ))
                lienzo = pygame.Surface(imagen.get_size(), pygame.SRCALPHA)
                lienzo.blit(figura, ((lienzo.get_width() - figura.get_width()) // 2,
                                     referencia.bottom - figura.get_height()))
                alineados.append(lienzo)
            self.walk = alineados

        self.fuente = pygame.font.SysFont(
            "Arial", 13
        )

    def _cargar(self, archivo):
        ruta = "assets/characters/eddard/combat/" + archivo

        if not os.path.isfile(ruta):
            return None

        try:
            imagen = pygame.image.load(ruta).convert_alpha()
            return pygame.transform.smoothscale(imagen, (132, 176))
        except (pygame.error, OSError):
            return None

    def actualizar(self, dt, robert, enemigos):
        dt = min(max(float(dt), 0.0), 0.05)
        self.tiempo += dt
        self.tiempo_golpe = max(0.0, self.tiempo_golpe - dt)

        self.espera = max(
            0.0,
            self.espera - dt
        )

        self.caminando = False

        # Resolver un ataque previamente preparado.
        if self.objetivo is not None:
            self.impacto -= dt

            if self.impacto <= 0:
                enemigo = self.objetivo
                self.objetivo = None
                self.tiempo_golpe = 0.18

                distancia = abs(
                    enemigo.rect.centerx
                    - self.rect.centerx
                )

                frontal = (
                    (enemigo.rect.centerx - self.rect.centerx) * self.direccion >= 0
                )
                alineado = (
                    enemigo.rect.bottom > self.rect.top
                    and enemigo.rect.top < self.rect.bottom
                )
                if (enemigo in enemigos and not enemigo.muerto
                        and distancia <= 125 and frontal and alineado):
                    if isinstance(enemigo, GuardiaCampanas):
                        enemigo.recibir_impacto(9, self.rect.centerx)
                    else:
                        enemigo.recibir_danio(9)

            return

        if self.tiempo_golpe > 0:
            return

        # Solo ayuda contra enemigos próximos a Robert.
        cercanos = [
            enemigo
            for enemigo in enemigos
            if (
                not enemigo.muerto
                and abs(
                    enemigo.rect.centerx
                    - robert.rect.centerx
                ) <= 450
            )
        ]

        if cercanos:
            objetivo = min(
                cercanos,
                key=lambda enemigo: abs(
                    enemigo.rect.centerx
                    - self.rect.centerx
                )
            )

            destino = objetivo.rect.centerx
            margen = 100

        else:
            objetivo = None
            destino = robert.rect.centerx - 100
            margen = 35

        distancia = destino - self.rect.centerx

        if abs(distancia) > margen:
            self.direccion = (
                1 if distancia > 0 else -1
            )

            paso = min(
                abs(distancia) - margen,
                210 * dt
            )

            anterior = self.rect.x
            self.rect.x += round(paso * self.direccion)

            self.rect.clamp_ip(
                pygame.Rect(
                    0,
                    0,
                    self.ancho_mundo,
                    self.suelo_y
                )
            )

            desplazamiento = abs(self.rect.x - anterior)
            self.distancia_caminada += desplazamiento
            self.caminando = desplazamiento > 0

        elif objetivo is not None and self.espera <= 0:
            self.direccion = (
                1 if distancia >= 0 else -1
            )

            self.objetivo = objetivo
            self.impacto = 0.30
            self.espera = 1.20

    def _imagen_actual(self):
        ejecutando_golpe = (
            self.tiempo_golpe > 0
            or (self.objetivo is not None and self.impacto <= 0.12)
        )
        if ejecutando_golpe and self.attack is not None:
            return self.attack
        if self.caminando and self.walk:
            indice = int(self.distancia_caminada / 24.0) % len(self.walk)
            return self.walk[indice]
        return self.idle

    def dibujar(self, pantalla, camara_x):
        imagen = self._imagen_actual()

        x = self.rect.centerx - camara_x

        if imagen is not None:
            if self.direccion < 0:
                imagen = pygame.transform.flip(
                    imagen,
                    True,
                    False
                )

            pantalla.blit(
                imagen,
                imagen.get_rect(
                    midbottom=(x, self.suelo_y)
                )
            )



class HosterComandante:
    """Comandante en retaguardia; sus órdenes no causan daño directo."""

    def __init__(self, suelo_y, ancho_mundo):
        self.suelo_y = suelo_y
        self.x = min(240, ancho_mundo - 80)
        self.idle = self._cargar("idle/idle_01.png")
        self.command = self._cargar("command/command_01.png")
        self.fuente = pygame.font.SysFont("Arial", 13, bold=True)

    def _cargar(self, archivo):
        ruta = "assets/characters/hoster/" + archivo
        if not os.path.isfile(ruta):
            return None
        try:
            imagen = pygame.image.load(ruta).convert_alpha()
            return pygame.transform.smoothscale(imagen, (150, 200))
        except (pygame.error, OSError):
            return None

    def _imagen_actual(self, dando_ordenes):
        if dando_ordenes and self.command is not None:
            return self.command
        return self.idle

    def dibujar(self, pantalla, camara_x, dando_ordenes=False):
        imagen = self._imagen_actual(dando_ordenes)
        x = round(self.x - camara_x)
        fuera_de_vista = x < 80 or x > pantalla.get_width() - 80
        if fuera_de_vista:
            if not dando_ordenes:
                return
            # Retrato de diálogo: no desplaza al comandante en el mundo.
            if imagen is not None:
                retrato = imagen.subsurface((0, 0, 150, 120))
                panel = pygame.Surface((164, 142), pygame.SRCALPHA)
                panel.fill((20, 24, 30, 220))
                panel.blit(retrato, (7, 2))
                nombre = self.fuente.render("HOSTER TULLY", True, (220, 195, 140))
                panel.blit(nombre, ((164 - nombre.get_width()) // 2, 124))
                pantalla.blit(panel, (pantalla.get_width() - 180, 90))
            return
        if imagen is not None:
            imagen = pygame.transform.smoothscale(imagen, (132, 176))
            pantalla.blit(imagen, imagen.get_rect(midbottom=(x, self.suelo_y)))


class BatallaCampanasScene(SeptoPiedraScene):
    """Batalla de tres oleadas con apoyo de Eddard."""

    FONDO_CLAVE = "plaza"

    def reiniciar(self):
        super().reiniciar()

        self.habitantes = []

        self.hoster = HosterComandante(self.suelo_y, self.world_width)
        self.oleada = -1
        self.oleadas_completadas = 0

        self.eddard = EddardAliado(
            self.suelo_y,
            self.world_width
        )

        self._iniciar_dialogo(
            config.DIALOGOS_COMBATE,
            "siguiente_oleada"
        )

    def _avanzar_dialogo(self):
        origen = self.dialogo_origen

        super()._avanzar_dialogo()

        if (
            self.dialogo is None
            and origen == "siguiente_oleada"
        ):
            self.oleada += 1

            datos = config.OLEADAS_BATALLA[
                self.oleada
            ]

            self.enemigos = []
            for indice, ficha in enumerate(datos["enemigos"]):
                enemigo = GuardiaCampanas(
                    suelo_y=self.suelo_y,
                    defensivo=self.oleada >= 1,
                    mantener_puesto=self.oleada == 2,
                    **ficha
                )
                if self.oleada == 0:
                    # La infantería intenta envolver a Robert desde ambos lados.
                    lado = -1 if indice % 2 == 0 else 1
                    x = self.robert.rect.centerx + lado * (260 + indice * 80)
                    enemigo.rect.x = max(0, min(
                        self.world_width - enemigo.rect.width, x
                    ))
                    enemigo.puesto_x = enemigo.rect.centerx
                enemigo.direccion = (
                    1 if self.robert.rect.centerx >= enemigo.rect.centerx else -1
                )
                self.enemigos.append(enemigo)

            self.patrulla_activa = True
            self.patrulla_derrotada = False

            self._mostrar_mensaje(
                datos["nombre"],
                3.0
            )

    def _aplicar_ataque_robert(self):
        hitbox = self.robert.obtener_hitbox_ataque()
        if hitbox is None:
            return
        for enemigo in self.enemigos:
            if (enemigo.muerto or not hitbox.colliderect(enemigo.rect)
                    or self.robert.ya_golpeo(enemigo.identificador)):
                continue
            if isinstance(enemigo, GuardiaCampanas):
                enemigo.recibir_impacto(
                    self.robert.danio_actual,
                    self.robert.rect.centerx,
                    fuerte=self.robert.estado == "attack_heavy"
                )
            else:
                enemigo.recibir_danio(self.robert.danio_actual)
            self.robert.registrar_golpe(enemigo.identificador)

    def _actualizar_enemigos(self, dt):
        super()._actualizar_enemigos(dt)

        if self.robert.vida > 0:
            self.eddard.actualizar(
                dt,
                self.robert,
                self.enemigos
            )
            self._separar_combatientes()

    def actualizar(self, dt):
        if (self.estado != "jugando" or self.dialogo is not None
                or self.mostrar_ayuda or self.terminada or self.solicita_salir):
            return
        super().actualizar(dt)

        if (
            self.estado != "jugando"
            or not self.patrulla_derrotada
        ):
            return

        self.patrulla_derrotada = False
        self.patrulla_activa = False

        self.eddard.objetivo = None
        self.eddard.impacto = 0.0
        self.eddard.tiempo_golpe = 0.0
        self.eddard.caminando = False

        self.oleadas_completadas += 1
        self.mensaje = ""
        self.tiempo_mensaje = 0.0
        # El apoyo aliado avanza únicamente cuando se despeja la oleada.
        self.eddard.rect.centerx = min(
            self.world_width - 80,
            max(self.eddard.rect.centerx, self.robert.rect.centerx - 100)
        )

        if (
            self.oleadas_completadas
            == len(config.OLEADAS_BATALLA)
        ):
            self.estado = "completada"

        else:
            siguiente = config.OLEADAS_BATALLA[
                self.oleada + 1
            ]

            self._iniciar_dialogo(
                [
                    (
                        "Hoster Tully",
                        "¡Mantened la formación! "
                        "La calle está despejada. ¡Avanzad hasta la siguiente posición!"
                    ),
                    (
                        "Eddard Stark",
                        siguiente["nombre"]
                        + ". ¡Robert, sigamos avanzando!"
                    )
                ],
                "siguiente_oleada"
            )

    def _interactuar(self):
        self._mostrar_mensaje(
            "Despeja la plaza junto a Eddard."
        )

    def _lista_objetivos(self):
        return "LA BATALLA DE LAS CALLES", [
            "Rechaza a la infantería",
            "Derrota a la guardia de Connington",
            "Despeja la plaza",
        ], self.oleadas_completadas

    def _objetivo_actual(self):
        if self.estado == "completada":
            return "Las tres oleadas han sido derrotadas."

        if self.oleada < 0:
            return "Escucha a tus aliados."

        restantes = sum(
            not enemigo.muerto
            for enemigo in self.enemigos
        )

        return (
            f"Oleada {self.oleada + 1}/3 · "
            f"Enemigos restantes: {restantes}"
        )

    def _dibujar_escenario(self, pantalla):
        self._dibujar_fondo(pantalla)

        self._dibujar_encabezado(
            pantalla,
            "BATALLA DE LAS CALLES · SEPTO DE PIEDRA"
        )

        dando_ordenes = bool(
            self.dialogo
            and self.dialogo[self.indice_dialogo][0] == "Hoster Tully"
        )
        self.hoster.dibujar(pantalla, self.camara_x, dando_ordenes)
        self.eddard.dibujar(
            pantalla,
            self.camara_x
        )

    def _dibujar_overlay(self, pantalla, titulo, texto):
        if (
            self.estado == "completada"
            and not self.mostrar_ayuda
        ):
            titulo = "LA PLAZA ESTÁ DESPEJADA"
            texto = (
                "Tres oleadas derrotadas. "
                "ENTER · Continuar"
            )

        super()._dibujar_overlay(
            pantalla,
            titulo,
            texto
        )