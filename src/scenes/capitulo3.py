"""Capítulo III: La Batalla de las Campanas. Escenas 1 a 8."""

import os
import pygame

from src.data import capitulo3_config as config
from src.entities.enemy import Enemy
from src.scenes.septo_piedra import SeptoPiedraScene
from src.scenes.batalla_campanas import BatallaCampanasScene
from src.scenes.jefe_campanas import JefeCampanasScene


class CampanasScene(SeptoPiedraScene):
    FONDO_CLAVE = "plaza"
    """Dos patrullas y resistencia hasta la llegada de los aliados."""

    def reiniciar(self):
        super().reiniciar()
        self.habitantes = []
        self.refugio_x = min(1570, self.world_width - 150)
        self.fase = "patrullas"
        self.numero_patrulla = 0
        self.resistencia_restante = 20.0
        self._crear_patrulla()
        self._iniciar_dialogo(config.DIALOGOS_CAMPANAS)

    def _crear_patrulla(self):
        self.numero_patrulla += 1
        self.enemigos = [
            Enemy(suelo_y=self.suelo_y, **datos)
            for datos in config.PATRULLA_CAMPANAS
        ]
        # La segunda patrulla entra por delante de Robert.
        if self.numero_patrulla == 2:
            for indice, enemigo in enumerate(self.enemigos):
                enemigo.rect.x = max(0, min(
                    self.world_width - enemigo.rect.width,
                    self.robert.rect.centerx + 280 + indice * 150
                ))
        self.patrulla_activa = True
        self.patrulla_derrotada = False

    def _interactuar(self):
        if self.fase != "habitantes":
            self._mostrar_mensaje(self._objetivo_actual())
            return
        if abs(self.robert.rect.centerx - self.refugio_x) > 125:
            self._mostrar_mensaje("Acércate a los habitantes de la plaza.")
            return
        self._iniciar_dialogo([
            ("Habitante", "¡Lord Robert! Vuestros aliados se acercan, "
             "pero los realistas siguen entrando en la plaza."),
            ("Robert Baratheon", "Poneos a salvo. Yo los mantendré "
             "ocupados hasta que lleguen nuestros hombres.")
        ], "iniciar_resistencia")

    def _avanzar_dialogo(self):
        origen = self.dialogo_origen
        super()._avanzar_dialogo()
        if self.dialogo is None and origen == "iniciar_resistencia":
            self.fase = "resistencia"
            self.resistencia_restante = 20.0
            self.enemigos = []
            # Refuerzos desde ambos lados de la plaza.
            for indice, datos in enumerate(config.PATRULLA_CAMPANAS):
                enemigo = Enemy(suelo_y=self.suelo_y, **datos)
                lado = -1 if indice % 2 == 0 else 1
                enemigo.rect.x = max(0, min(
                    self.world_width - enemigo.rect.width,
                    self.robert.rect.centerx + lado * 320
                ))
                self.enemigos.append(enemigo)
            self.patrulla_activa = True
            self.patrulla_derrotada = False
            self._mostrar_mensaje("¡Resiste! Los aliados están cerca.", 3.0)

    def actualizar(self, dt):
        if (self.estado != "jugando" or self.dialogo is not None
                or self.mostrar_ayuda or self.terminada or self.solicita_salir):
            return
        dt = min(max(float(dt), 0.0), 0.05)
        super().actualizar(dt)
        # Una derrota siempre tiene prioridad sobre el avance de fase.
        if self.estado != "jugando":
            return
        if self.fase == "patrullas" and self.patrulla_derrotada:
            if self.numero_patrulla < 2:
                self._crear_patrulla()
                self._mostrar_mensaje("¡Otra patrulla bloquea la plaza!", 3.0)
            else:
                self.fase = "habitantes"
                self.patrulla_activa = False
                self._mostrar_mensaje(
                    "Camino despejado. Reúnete con los habitantes y pulsa E.",
                    4.0
                )
        elif self.fase == "resistencia":
            self.resistencia_restante = max(
                0.0, self.resistencia_restante - dt
            )
            # El texto de la escena base habla de otra vivienda segura.
            if self.patrulla_derrotada:
                self.mensaje = "La plaza resiste. Los aliados están llegando."
            if self.resistencia_restante <= 0:
                self.fase = "aliados"
                self.estado = "completada"
                self.patrulla_activa = False
                self.enemigos = []
                self._mostrar_mensaje(
                    "¡Los cuernos anuncian la llegada de los aliados!", 4.0
                )

    def _lista_objetivos(self):
        paso = {"patrullas": 0, "habitantes": 1, "resistencia": 2, "aliados": 3}[self.fase]
        return "LAS CAMPANAS", [
            "Derrota las dos patrullas",
            "Reúnete con los habitantes",
            "Resiste hasta que lleguen los aliados",
        ], paso

    def _objetivo_actual(self):
        if self.fase == "patrullas":
            restantes = sum(not e.muerto for e in self.enemigos)
            return (f"Patrulla {self.numero_patrulla}/2 · "
                    f"Enemigos restantes: {restantes}")
        if self.fase == "habitantes":
            return "Reúnete con los habitantes de la plaza y pulsa E."
        if self.fase == "resistencia":
            segundos = int(self.resistencia_restante + 0.999)
            return f"Resiste hasta la llegada de los aliados: {segundos} s."
        return "Los aliados han llegado. ENTER · Continuar."

    def _dibujar_habitantes(self, pantalla):
        if self.fase not in ("patrullas", "habitantes"):
            return
        for clave, desplazamiento in (("habitante_1", -45), ("habitante_2", 45)):
            self._dibujar_habitante(pantalla, {
                "id": clave,
                "x": self.refugio_x + desplazamiento,
                "hablado": True
            })

    def _dibujar_marcador(self, pantalla, x, etiqueta):
        super()._dibujar_marcador(pantalla, x, "HABITANTES REBELDES")

    def _dibujar_escenario(self, pantalla):
        self._dibujar_fondo(pantalla)
        self._dibujar_encabezado(
            pantalla, "SEPTO DE PIEDRA · PLAZA DE LAS CAMPANAS"
        )

    def _dibujar_overlay(self, pantalla, titulo, texto):
        if self.estado == "completada" and not self.mostrar_ayuda:
            titulo = "LOS ALIADOS HAN LLEGADO"
            texto = "Se escuchan cuernos desde las afueras. ENTER · Continuar"
        super()._dibujar_overlay(pantalla, titulo, texto)


class Capitulo3Scene:
    """Conecta las ocho escenas del capítulo III."""

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

        self.titulo = pygame.font.SysFont(
            "Georgia", 27, bold=True
        )

        self.nombre = pygame.font.SysFont(
            "Georgia", 19, bold=True
        )

        self.fuente = pygame.font.SysFont(
            "Georgia", 19
        )

        self.pequena = pygame.font.SysFont(
            "Arial", 14
        )

        self.dorado = (220, 185, 120)
        self.blanco = (240, 235, 225)
        self.gris = (190, 188, 180)

        self.fondo = self._cargar_fondo(
            config.FONDOS.get("exterior"),
            recortar=True
        )

        self.fondo_plaza = self._cargar_fondo(
            config.FONDOS.get(
                "plaza",
                "assets/backgrounds/capitulo_03/plaza_campanas.png"
            )
        )

        self.fondo_final = self._cargar_fondo(
            config.FONDOS.get(
                "cierre",
                "assets/backgrounds/capitulo_03/cierre_campanas.png"
            )
        )

        self.fondos_cinematicas = {
            estado: self._cargar_fondo(
                "assets/backgrounds/capitulo_03/" + archivo
            )
            for estado, archivo in {
                "escena1": "llegada_robert.png",
                "escena3": "busqueda_connington.png",
                "escena5": "reencuentro_aliados.png",
                "escena8": "victoria_campanas.png",
            }.items()
        }
        victoria = self.fondos_cinematicas.get("escena8")
        if victoria is not None:
            self.fondo_final = victoria

        self.reiniciar()

    def _cargar_fondo(self, ruta, recortar=False):
        if not ruta or not os.path.isfile(ruta):
            return None

        try:
            imagen = pygame.image.load(ruta).convert()
        except (pygame.error, OSError):
            return None

        if (
            recortar
            and imagen.get_height() == self.alto
            and imagen.get_width() >= self.ancho
        ):
            x = (
                imagen.get_width() - self.ancho
            ) // 2

            return imagen.subsurface(
                (x, 0, self.ancho, self.alto)
            ).copy()

        return pygame.transform.smoothscale(
            imagen,
            (self.ancho, self.alto)
        )

    def reiniciar(self):
        self.solicita_salir = False
        self.terminada = False

        self.escondite = None
        self.campanas = None
        self.batalla = None
        self.jefe = None

        self.vida_jefe = 100
        self.tutorial = None

        self._cinematica(
            "escena1",
            "UN REFUGIO ENTRE LAS SOMBRAS",
            config.ESCENA_1
        )

    def _cinematica(self, estado, titulo, lineas):
        self.estado = estado
        self.titulo_actual = titulo
        self.lineas = list(lineas)
        self.indice = 0

    def _iniciar_cierre(self):
        lineas = list(config.ESCENA_8)

        # Narración completa del guion maestro.
        narracion = (
            "Las campanas de Septo de Piedra anunciaron la derrota "
            "de las fuerzas reales. Robert Baratheon había sobrevivido. "
            "La rebelión había encontrado nuevos aliados y la Corona "
            "había perdido la oportunidad de acabar con ella."
        )

        if lineas and lineas[-1][0] == "Narrador":
            lineas[-1] = (
                "Narrador",
                narracion
            )

        else:
            lineas.append(
                ("Narrador", narracion)
            )

        self._cinematica(
            "escena8",
            "EL PRECIO DE LAS CAMPANAS",
            lineas
        )

    def _iniciar_jugable(self, clave):
        clases = {
            "escondite": SeptoPiedraScene,
            "campanas": CampanasScene,
            "batalla": BatallaCampanasScene,
        }
        if clave == "jefe":
            escena = JefeCampanasScene(self.ancho, self.alto, self.vida_jefe)
        else:
            escena = clases[clave](self.ancho, self.alto)
        setattr(self, clave, escena)
        self.estado = clave
        self.tutorial = None
        avisos = {
            "escondite": "Acércate a los habitantes y pulsa E. H / F1: controles.",
            "campanas": "Despeja el camino y reúnete con los habitantes.",
            "batalla": "Eddard te apoyará. Hoster dirige a los hombres de los Ríos.",
            "jefe": "K rompe la defensa del capitán. Ataca cuando se recupere.",
        }
        escena._mostrar_mensaje(avisos[clave], 5.0)

    def manejar_evento(self, evento):
        if (
            evento.type == pygame.KEYDOWN
            and evento.key == pygame.K_ESCAPE
        ):
            self.solicita_salir = True
            return

        escenas = {
            "escondite": self.escondite,
            "campanas": self.campanas,
            "batalla": self.batalla,
            "jefe": self.jefe
        }

        if self.estado in escenas:
            escenas[self.estado].manejar_evento(
                evento
            )
            return

        if evento.type != pygame.KEYDOWN:
            return

        if evento.key not in (
            pygame.K_RETURN,
            pygame.K_SPACE
        ):
            return

        if self.estado == "completada":
            self.solicita_salir = True
            return

        if self.estado.startswith("escena"):
            self.indice += 1

            if self.indice >= len(self.lineas):
                if self.estado == "escena8":
                    self.estado = "completada"
                    self.terminada = True
                    return

                siguientes = {
                    "escena1": "escondite",
                    "escena3": "campanas",
                    "escena5": "batalla"
                }

                self._iniciar_jugable(siguientes[self.estado])

    def actualizar(self, dt):
        if self.solicita_salir:
            return

        if self.estado == "escondite":
            self.escondite.actualizar(dt)

            if self.escondite.terminada:
                self._cinematica(
                    "escena3",
                    "LA BÚSQUEDA DEL REBELDE",
                    config.ESCENA_3
                )

        elif self.estado == "campanas":
            self.campanas.actualizar(dt)

            if self.campanas.terminada:
                self._cinematica(
                    "escena5",
                    "LOS LOBOS Y EL PEZ",
                    config.ESCENA_5
                )

        elif self.estado == "batalla":
            self.batalla.actualizar(dt)

            if self.batalla.terminada:
                self.vida_jefe = (
                    self.batalla.robert.vida
                )

                self._iniciar_jugable("jefe")

        elif self.estado == "jefe":
            self.jefe.actualizar(dt)

            if self.jefe.terminada:
                self._iniciar_cierre()

    def dibujar(self, pantalla):
        escenas = {
            "escondite": self.escondite,
            "campanas": self.campanas,
            "batalla": self.batalla,
            "jefe": self.jefe
        }

        if self.estado in escenas:
            escenas[self.estado].dibujar(
                pantalla
            )
            return

        pantalla.fill((24, 27, 32))

        if self.estado.startswith("escena"):
            self._dibujar_cinematica(pantalla)

        elif self.estado == "completada":
            self._dibujar_final(pantalla)

    def _dibujar_cinematica(self, pantalla):
        fondo = self.fondos_cinematicas.get(self.estado)
        if fondo is None:
            fondo = self.fondo_final if self.estado == "escena8" else self.fondo

        if fondo is not None:
            pantalla.blit(fondo, (0, 0))

        capa = pygame.Surface(
            (self.ancho, self.alto),
            pygame.SRCALPHA
        )

        capa.fill((0, 0, 0, 25))
        pantalla.blit(capa, (0, 0))

        self._centrar(
            pantalla,
            self.titulo_actual,
            self.titulo,
            self.dorado,
            32
        )

        personaje, texto = self.lineas[
            self.indice
        ]

        lineas = self._envolver(
            texto,
            self.ancho - 100
        )

        alto_panel = max(
            132,
            80 + len(lineas) * 24
        )

        panel = pygame.Surface(
            (self.ancho - 48, alto_panel),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            panel,
            (12, 14, 19, 240),
            panel.get_rect(),
            border_radius=8
        )

        pygame.draw.rect(
            panel,
            self.dorado,
            panel.get_rect(),
            2,
            border_radius=8
        )

        panel.blit(
            self.nombre.render(
                personaje,
                True,
                self.dorado
            ),
            (18, 12)
        )

        for i, linea in enumerate(lineas):
            panel.blit(
                self.fuente.render(
                    linea,
                    True,
                    self.blanco
                ),
                (18, 44 + i * 24)
            )

        panel.blit(
            self.pequena.render(
                "ENTER / ESPACIO · Continuar",
                True,
                self.gris
            ),
            (18, alto_panel - 24)
        )

        pantalla.blit(
            panel,
            (24, self.alto - alto_panel - 16)
        )

    def _dibujar_final(self, pantalla):
        if self.fondo_final is not None:
            pantalla.blit(
                self.fondo_final,
                (0, 0)
            )

            sombra = pygame.Surface(
                (self.ancho, self.alto),
                pygame.SRCALPHA
            )

            sombra.fill((0, 0, 0, 145))
            pantalla.blit(sombra, (0, 0))

        textos = [
            (
                "CAPÍTULO III COMPLETADO",
                105,
                self.titulo,
                self.dorado
            ),
            (
                "LA BATALLA DE LAS CAMPANAS",
                160,
                self.nombre,
                self.blanco
            ),
            (
                "Robert ha sobrevivido. Connington se ha retirado.",
                245,
                self.fuente,
                self.blanco
            ),
            (
                "El ciervo, el lobo huargo y la trucha",
                305,
                self.fuente,
                self.dorado
            ),
            (
                "ondean juntos sobre Septo de Piedra.",
                335,
                self.fuente,
                self.dorado
            ),
            (
                "ENTER / ESPACIO / ESC · Volver al menú",
                self.alto - 65,
                self.pequena,
                self.gris
            )
        ]

        for texto, y, fuente, color in textos:
            self._centrar(
                pantalla,
                texto,
                fuente,
                color,
                y
            )

    def _centrar(
        self,
        pantalla,
        texto,
        fuente,
        color,
        y
    ):
        imagen = fuente.render(
            texto,
            True,
            color
        )

        pantalla.blit(
            imagen,
            ((self.ancho - imagen.get_width()) // 2, y)
        )

    def _envolver(self, texto, ancho):
        lineas = []
        actual = ""

        for palabra in texto.split():
            prueba = (
                actual + " " + palabra
            ).strip()

            if (
                actual
                and self.fuente.size(prueba)[0] > ancho
            ):
                lineas.append(actual)
                actual = palabra

            else:
                actual = prueba

        if actual:
            lineas.append(actual)

        return lineas