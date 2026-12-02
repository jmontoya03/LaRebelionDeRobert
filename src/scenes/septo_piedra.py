import os
import pygame

from src.data import capitulo3_config as config
from src.entities.robert import Robert
from src.entities.enemy import Enemy
from src.systems.hud import HUDSystem


class SeptoPiedraScene:
    """Exploracion jugable de las calles de Septo de Piedra."""

    FONDO_CLAVE = "calles"

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.world_width = config.ANCHO_MUNDO
        self.suelo_y = config.SUELO_Y

        self.fuente = pygame.font.SysFont("Arial", 17)
        self.pequena = pygame.font.SysFont("Arial", 13)
        self.nombre = pygame.font.SysFont("Georgia", 19, bold=True)
        self.titulo = pygame.font.SysFont("Georgia", 26, bold=True)
        self.dialogo_fuente = pygame.font.SysFont("Georgia", 18)

        self.dorado = (220, 185, 120)
        self.blanco = (240, 235, 225)
        self.gris = (185, 185, 185)

        self.fondo_escenario = None
        ruta = config.FONDOS.get(self.FONDO_CLAVE)
        if ruta and os.path.isfile(ruta):
            try:
                imagen = pygame.image.load(ruta).convert()
                self.fondo_escenario = pygame.transform.smoothscale(
                    imagen, (self.world_width, self.alto)
                )
            except (pygame.error, OSError):
                self.fondo_escenario = None
        self.sprites_habitantes = {}
        for clave in ("habitante_1", "habitante_2"):
            ruta = f"assets/characters/{clave}/idle/idle_01.png"
            imagen = None
            if os.path.isfile(ruta):
                try:
                    original = pygame.image.load(ruta).convert_alpha()
                    limites = original.get_bounding_rect(min_alpha=24)
                    if limites.width and limites.height:
                        original = original.subsurface(limites).copy()
                        alto = 150
                        ancho = max(1, round(original.get_width() * alto / original.get_height()))
                        imagen = pygame.transform.smoothscale(original, (ancho, alto))
                except (pygame.error, OSError):
                    pass
            self.sprites_habitantes[clave] = imagen

        self.interfaz = HUDSystem()
        self.reiniciar()

    def reiniciar(self):
        self.robert = Robert(
            config.POSICION_INICIAL_ROBERT,
            self.suelo_y,
            self.world_width
        )

        # Escala de Robert para las calles y la plaza del capítulo III.
        # Se mantiene la misma proporción en todos los estados de animación.
        escala = 0.75
        for estado, frames in self.robert.animaciones.items():
            self.robert.animaciones[estado] = [
                pygame.transform.smoothscale(
                    imagen,
                    (max(1, round(imagen.get_width() * escala)),
                     max(1, round(imagen.get_height() * escala)))
                )
                for imagen in frames
            ]
        self.robert.tamano_sprite = (135, 180)

        lineas = config.DIALOGOS_EXPLORACION

        self.habitantes = [
            {
                "id": "habitante_1",
                "x": 430,
                "lineas": lineas[:2],
                "hablado": False
            },
            {
                "id": "habitante_2",
                "x": 670,
                "lineas": lineas[2:4],
                "hablado": False
            },
        ]

        self.enemigos = []
        self.patrulla_activa = False
        self.patrulla_derrotada = False

        self.refugio_x = 1740
        self.camara_x = 0

        self.dialogo = None
        self.indice_dialogo = 0
        self.dialogo_origen = None

        self.estado = "jugando"
        self.terminada = False
        self.solicita_salir = False
        self.mostrar_ayuda = False

        self.mensaje = ""
        self.tiempo_mensaje = 0.0

    # --------------------------------------------------------
    # DIALOGOS E INTERACCIONES
    # --------------------------------------------------------

    def _iniciar_dialogo(self, lineas, origen=None):
        self.dialogo = list(lineas)
        self.indice_dialogo = 0
        self.dialogo_origen = origen

    def _avanzar_dialogo(self):
        if self.dialogo is None:
            return

        self.indice_dialogo += 1

        if self.indice_dialogo < len(self.dialogo):
            return

        origen = self.dialogo_origen

        self.dialogo = None
        self.dialogo_origen = None
        self.indice_dialogo = 0

        if origen in ("habitante_1", "habitante_2"):

            for habitante in self.habitantes:
                if habitante["id"] == origen:
                    habitante["hablado"] = True
                    break

            if all(h["hablado"] for h in self.habitantes):
                self._activar_patrulla()

    def _activar_patrulla(self):
        if self.patrulla_activa:
            return

        self.patrulla_activa = True

        self.enemigos = [
            Enemy(suelo_y=self.suelo_y, **datos)
            for datos in config.PATRULLA_ESCONDITE
        ]

        self._iniciar_dialogo(
            config.DIALOGO_PATRULLA,
            "patrulla"
        )

    def _interactuar(self):
        if self.dialogo is not None or self.estado != "jugando":
            return

        for habitante in self.habitantes:

            if habitante["hablado"]:
                continue

            distancia = abs(
                self.robert.rect.centerx - habitante["x"]
            )

            if distancia <= 115:
                self._iniciar_dialogo(
                    habitante["lineas"],
                    habitante["id"]
                )
                return

        if self.patrulla_derrotada:

            distancia = abs(
                self.robert.rect.centerx - self.refugio_x
            )

            if distancia <= 125:
                self.estado = "completada"
                return

        self._mostrar_mensaje(
            "No hay nadie con quien interactuar aquí."
        )

    def _mostrar_mensaje(self, texto, duracion=2.0):
        self.mensaje = texto
        self.tiempo_mensaje = duracion

    # --------------------------------------------------------
    # EVENTOS
    # --------------------------------------------------------

    def manejar_evento(self, evento):

        if evento.type != pygame.KEYDOWN:
            return

        if evento.key == pygame.K_ESCAPE:
            self.solicita_salir = True
            return

        if self.estado == "derrota":
            if evento.key == pygame.K_RETURN:
                self.reiniciar()
            return

        if self.estado == "completada":
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.terminada = True
            return

        if self.dialogo is not None:
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self._avanzar_dialogo()
            return

        if evento.key in (pygame.K_F1, pygame.K_h):
            self.mostrar_ayuda = not self.mostrar_ayuda
            return

        if self.mostrar_ayuda:
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.mostrar_ayuda = False
            return

        if evento.key == pygame.K_e:
            self._interactuar()

        elif evento.key == pygame.K_SPACE:
            self.robert.saltar()

        elif evento.key == pygame.K_j:
            self.robert.iniciar_ataque(fuerte=False)

        elif evento.key == pygame.K_k:
            self.robert.iniciar_ataque(fuerte=True)

    # --------------------------------------------------------
    # ACTUALIZACION Y COMBATE
    # --------------------------------------------------------

    def actualizar(self, dt):

        if (
            self.terminada
            or self.solicita_salir
            or self.estado != "jugando"
            or self.dialogo is not None
            or self.mostrar_ayuda
        ):
            return

        dt = min(float(dt), 0.05)

        self.tiempo_mensaje = max(
            0.0,
            self.tiempo_mensaje - dt
        )

        teclas = pygame.key.get_pressed()
        direccion = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direccion = -1

        elif teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direccion = 1

        self.robert.establecer_bloqueo(
            teclas[pygame.K_l]
        )

        self.robert.mover(direccion, dt)
        self.robert.actualizar(dt)

        if self.patrulla_activa and not self.patrulla_derrotada:

            self._actualizar_enemigos(dt)
            self._aplicar_ataque_robert()

            if not self.enemigos:
                self.patrulla_derrotada = True

                self._mostrar_mensaje(
                    "Patrulla derrotada. Busca la vivienda segura.",
                    3.0
                )

        if self.robert.vida <= 0:
            self.estado = "derrota"

        self.camara_x = int(
            self.robert.rect.centerx - self.ancho * 0.42
        )

        self.camara_x = max(
            0,
            min(
                self.camara_x,
                self.world_width - self.ancho
            )
        )

    def _actualizar_enemigos(self, dt):
        self._ajustar_escala_enemigos()

        for enemigo in list(self.enemigos):

            danio = enemigo.actualizar(
                dt,
                self.robert.rect
            )

            if danio:
                self.robert.recibir_danio(
                    danio,
                    enemigo.rect.centerx
                )

            enemigo.rect.left = max(
                0,
                enemigo.rect.left
            )

            enemigo.rect.right = min(
                self.world_width,
                enemigo.rect.right
            )

            if (
                enemigo.muerto
                and enemigo.tiempo_muerte >= enemigo.duracion_muerte
            ):
                self.enemigos.remove(enemigo)

        self._separar_combatientes()

    def _ajustar_escala_enemigos(self):
        for enemigo in self.enemigos:
            if getattr(enemigo, "_escala_capitulo3", False):
                continue
            for estado, frames in enemigo.animaciones.items():
                enemigo.animaciones[estado] = [
                    pygame.transform.smoothscale(imagen, (
                        max(1, round(imagen.get_width() * 0.90)),
                        max(1, round(imagen.get_height() * 0.90))
                    )) for imagen in frames
                ]
            enemigo._escala_capitulo3 = True

    def _separar_combatientes(self):
        # Robert conserva el control de su posición; los demás ceden espacio.
        enemigos = [e for e in self.enemigos if not e.muerto]
        actores = [self.robert] + enemigos
        aliado = getattr(self, "eddard", None)
        if aliado is not None and self.robert.vida > 0:
            actores.append(aliado)
        # Resolver también los grupos que llegan desde el mismo lado.
        for _ in range(max(2, len(actores) * 8)):
            ordenados = sorted(actores, key=lambda a: (
                a.rect.centerx, 0 if a is self.robert else 1,
                getattr(a, "identificador", -1)
            ))
            for izquierda, derecha in zip(ordenados, ordenados[1:]):
                if (izquierda.rect.bottom <= derecha.rect.top
                        or derecha.rect.bottom <= izquierda.rect.top):
                    continue
                margen = 34 if aliado in (izquierda, derecha) else 10
                solapamiento = izquierda.rect.right + margen - derecha.rect.left
                if solapamiento <= 0:
                    continue
                if izquierda is self.robert:
                    derecha.rect.x += solapamiento
                elif derecha is self.robert:
                    izquierda.rect.x -= solapamiento
                else:
                    mitad = solapamiento // 2
                    izquierda.rect.x -= mitad
                    derecha.rect.x += solapamiento - mitad
                for actor in (izquierda, derecha):
                    if actor is not self.robert:
                        actor.rect.x = max(0, min(
                            self.world_width - actor.rect.width, actor.rect.x
                        ))

    def _aplicar_ataque_robert(self):

        hitbox = self.robert.obtener_hitbox_ataque()

        if hitbox is None:
            return

        for enemigo in self.enemigos:

            if enemigo.muerto:
                continue

            if (
                hitbox.colliderect(enemigo.rect)
                and not self.robert.ya_golpeo(
                    enemigo.identificador
                )
            ):
                enemigo.recibir_danio(
                    self.robert.danio_actual
                )

                self.robert.registrar_golpe(
                    enemigo.identificador
                )

    # --------------------------------------------------------
    # OBJETIVOS
    # --------------------------------------------------------

    def _objetivo_actual(self):

        hablados = sum(
            h["hablado"]
            for h in self.habitantes
        )

        if hablados < len(self.habitantes):
            return f"Habla con los habitantes ({hablados}/2)."

        if not self.patrulla_derrotada:

            vivos = sum(
                not e.muerto
                for e in self.enemigos
            )

            return (
                f"Derrota a la patrulla realista "
                f"({vivos} restantes)."
            )

        return "Alcanza la vivienda segura y pulsa E."

    # --------------------------------------------------------
    # DIBUJO
    # --------------------------------------------------------

    def dibujar(self, pantalla):
        self._ajustar_escala_enemigos()

        self._dibujar_escenario(pantalla)

        self._dibujar_habitantes(pantalla)

        if self.patrulla_activa:

            for enemigo in self.enemigos:
                enemigo.dibujar(
                    pantalla,
                    self.camara_x
                )

        self.robert.dibujar(
            pantalla,
            self.camara_x
        )

        if self.patrulla_derrotada:

            self._dibujar_marcador(
                pantalla,
                self.refugio_x - self.camara_x,
                "REFUGIO"
            )

        self._dibujar_hud(pantalla)

        if self.dialogo is not None:

            nombre, texto = self.dialogo[
                self.indice_dialogo
            ]

            self._dibujar_dialogo(
                pantalla,
                nombre,
                texto
            )

        if self.tiempo_mensaje > 0 and self.dialogo is None:
            self._dibujar_mensaje(pantalla)

        if self.mostrar_ayuda:
            self._dibujar_ayuda(pantalla)

        elif self.estado == "derrota":

            self._dibujar_overlay(
                pantalla,
                "ROBERT HA CAIDO",
                "ENTER · Reintentar la exploracion"
            )

        elif self.estado == "completada":

            self._dibujar_overlay(
                pantalla,
                "UN REFUGIO SEGURO",
                "Robert ha conseguido ocultarse. ENTER · Continuar"
            )

    def _dibujar_habitantes(self, pantalla):
        for habitante in self.habitantes:
            self._dibujar_habitante(pantalla, habitante)

    def _dibujar_habitante(self, pantalla, habitante):
        x = round(habitante["x"] - self.camara_x)
        if x < -100 or x > self.ancho + 100:
            return
        imagen = self.sprites_habitantes.get(habitante["id"])
        if imagen is not None:
            if self.robert.rect.centerx < habitante["x"]:
                imagen = pygame.transform.flip(imagen, True, False)
            pantalla.blit(imagen, imagen.get_rect(midbottom=(x, self.suelo_y)))
        if not habitante.get("hablado", False):
            cerca = abs(self.robert.rect.centerx - habitante["x"]) <= 115
            etiqueta = "E · HABLAR" if cerca else "HABITANTE"
            texto = self.pequena.render(etiqueta, True, self.dorado)
            pantalla.blit(texto, (x - texto.get_width() // 2, self.suelo_y - 182))

    def _dibujar_fondo(self, pantalla):
        if self.fondo_escenario is not None:
            pantalla.blit(self.fondo_escenario, (-int(self.camara_x), 0))
        else:
            pantalla.fill((31, 34, 39))
            pygame.draw.rect(pantalla, (47, 43, 39), (
                0, self.suelo_y, self.ancho, self.alto - self.suelo_y
            ))
            pygame.draw.line(pantalla, (145, 125, 99),
                             (0, self.suelo_y), (self.ancho, self.suelo_y), 2)

    def _dibujar_escenario(self, pantalla):
        self._dibujar_fondo(pantalla)
        self._dibujar_encabezado(
            pantalla, "SEPTO DE PIEDRA · CALLES INTERIORES"
        )

    def _dibujar_encabezado(self, pantalla, titulo, subtitulo=None):
        # Reservar el espacio ocupado por la vida: x=14..329, y=14..108.
        x = 345
        ancho = max(1, self.ancho - x - 16)
        renglones = [(titulo, self.fuente, self.dorado, 20)]
        if subtitulo:
            renglones.append((subtitulo, self.pequena, self.gris, 47))
        for texto, fuente, color, y in renglones:
            imagen = fuente.render(texto, True, color)
            if imagen.get_width() > ancho:
                alto = max(1, round(imagen.get_height() * ancho / imagen.get_width()))
                imagen = pygame.transform.smoothscale(imagen, (ancho, alto))
            fondo = pygame.Surface((ancho + 8, imagen.get_height() + 6), pygame.SRCALPHA)
            fondo.fill((12, 14, 19, 190))
            pantalla.blit(fondo, (x - 4, y - 3))
            pantalla.blit(imagen, (x, y))

    def _dibujar_marcador(self, pantalla, x, etiqueta):

        x = int(x)

        if x < -100 or x > self.ancho + 100:
            return

        y = self.suelo_y - 165

        pygame.draw.polygon(
            pantalla,
            self.dorado,
            [
                (x, y - 8),
                (x + 8, y),
                (x, y + 8),
                (x - 8, y)
            ]
        )

        texto = self.pequena.render(
            etiqueta,
            True,
            self.blanco
        )

        pantalla.blit(
            texto,
            (x - texto.get_width() // 2, y - 28)
        )

    def _lista_objetivos(self):
        if self.estado == "completada":
            paso = 3
        elif self.patrulla_derrotada:
            paso = 2
        elif all(h["hablado"] for h in self.habitantes):
            paso = 1
        else:
            paso = 0
        return "EL CIERVO ESCONDIDO", [
            "Habla con los dos habitantes",
            "Derrota a la patrulla realista",
            "Alcanza la vivienda segura",
        ], paso

    def _dibujar_hud(self, pantalla):
        ui = self.interfaz
        vida = ui.crear_panel(300, 66)
        vida.blit(ui.fuente_titulo.render("ROBERT BARATHEON", True, ui.dorado), (12, 9))
        pygame.draw.rect(vida, (65, 35, 35), (12, 31, 276, 8))
        progreso = max(0, min(1, self.robert.vida / max(1, self.robert.vida_maxima)))
        pygame.draw.rect(vida, (170, 55, 48), (12, 31, round(276 * progreso), 8))
        vida.blit(ui.fuente_ayuda.render(
            f"Vida: {self.robert.vida}/{self.robert.vida_maxima}", True, ui.blanco
        ), (12, 44))
        pantalla.blit(vida, (16, 16))

        zona, objetivos, paso = self._lista_objetivos()
        paso = min(paso, len(objetivos))
        ancho = 340
        filas = []
        for texto in objetivos:
            filas.append(self._envolver(texto, ui.fuente_ayuda, ancho - 50))
        detalle = self._envolver(self._objetivo_actual(), self.pequena, ancho - 28)
        alto = 50 + sum(len(f) * 18 + 5 for f in filas) + len(detalle) * 16 + 27
        panel = ui.crear_panel(ancho, alto)
        panel.blit(ui.fuente_titulo.render(zona, True, ui.dorado), (14, 10))
        pygame.draw.line(panel, (100, 85, 60), (14, 31), (ancho - 14, 31))
        y = 41
        for i, lineas in enumerate(filas):
            color = ui.verde if i < paso else ui.dorado if i == paso else ui.gris
            if i < paso:
                pygame.draw.lines(panel, color, False, [(14,y+7),(18,y+11),(26,y+2)], 2)
            elif i == paso:
                pygame.draw.polygon(panel, color, [(20,y),(26,y+6),(20,y+12),(14,y+6)])
            else:
                pygame.draw.circle(panel, color, (20,y+6), 4, 1)
            for linea in lineas:
                panel.blit(ui.fuente_ayuda.render(linea, True, color), (34,y-2))
                y += 18
            y += 5
        for linea in detalle:
            panel.blit(self.pequena.render(linea, True, ui.blanco), (14,y+3))
            y += 16
        pygame.draw.rect(panel, (65,58,48), (14,alto-13,ancho-28,3))
        pygame.draw.rect(panel, ui.dorado, (14,alto-13,round((ancho-28)*paso/max(1,len(objetivos))),3))
        pantalla.blit(panel, (16, 90))
        ayuda = ui.fuente_ayuda.render("H / F1 · Controles", True, ui.gris)
        pantalla.blit(ayuda, (self.ancho-ayuda.get_width()-16, self.alto-24))

    def _dibujar_ayuda(self, pantalla):
        sombra = pygame.Surface((self.ancho,self.alto), pygame.SRCALPHA)
        sombra.fill((0,0,0,165)); pantalla.blit(sombra,(0,0))
        panel = self.interfaz.crear_panel(570, 365)
        panel.blit(self.titulo.render("CONTROLES", True, self.dorado), (24,18))
        controles = [
            ("A / D · Flechas", "Caminar"), ("ESPACIO", "Saltar"),
            ("E", "Hablar o interactuar"), ("J", "Ataque normal"),
            ("K", "Ataque fuerte"), ("L", "Bloquear"),
        ]
        for i,(tecla,accion) in enumerate(controles):
            y=78+i*35
            panel.blit(self.fuente.render(tecla,True,self.dorado),(24,y))
            panel.blit(self.fuente.render(accion,True,self.blanco),(255,y))
        panel.blit(self.pequena.render(
            "H / F1 / ENTER · Cerrar   |   ESC · Volver al menú", True, self.gris
        ),(24,328))
        pantalla.blit(panel, panel.get_rect(center=(self.ancho//2,self.alto//2)))

    def _dibujar_dialogo(self, pantalla, nombre, texto):

        ancho = self.ancho - 48

        panel = pygame.Surface(
            (ancho, 132),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            panel,
            (12, 14, 19, 235),
            panel.get_rect(),
            border_radius=8
        )

        pygame.draw.rect(
            panel,
            (190, 155, 91, 220),
            panel.get_rect(),
            2,
            border_radius=8
        )

        panel.blit(
            self.nombre.render(
                nombre,
                True,
                self.dorado
            ),
            (18, 12)
        )

        for i, linea in enumerate(
            self._envolver(
                texto,
                self.dialogo_fuente,
                ancho - 40
            )[:2]
        ):

            panel.blit(
                self.dialogo_fuente.render(
                    linea,
                    True,
                    self.blanco
                ),
                (18, 48 + i * 25)
            )

        ayuda = self.pequena.render(
            "ENTER / ESPACIO · Continuar",
            True,
            self.gris
        )

        panel.blit(
            ayuda,
            (ancho - ayuda.get_width() - 16, 108)
        )

        pantalla.blit(
            panel,
            (24, self.alto - 150)
        )

    def _dibujar_mensaje(self, pantalla):

        texto = self.fuente.render(
            self.mensaje,
            True,
            self.blanco
        )

        fondo = pygame.Surface(
            (texto.get_width() + 32, 38),
            pygame.SRCALPHA
        )

        fondo.fill((12, 14, 19, 225))

        x = (self.ancho - fondo.get_width()) // 2
        y = self.alto - 105

        pantalla.blit(fondo, (x, y))
        pantalla.blit(texto, (x + 16, y + 9))

    def _dibujar_overlay(self, pantalla, titulo, texto):

        capa = pygame.Surface(
            (self.ancho, self.alto),
            pygame.SRCALPHA
        )

        capa.fill((0, 0, 0, 185))
        pantalla.blit(capa, (0, 0))

        render = self.titulo.render(
            titulo,
            True,
            self.dorado
        )

        pantalla.blit(
            render,
            (
                self.ancho // 2 - render.get_width() // 2,
                self.alto // 2 - 55
            )
        )

        for i, linea in enumerate(
            self._envolver(
                texto,
                self.fuente,
                self.ancho - 100
            )
        ):

            render = self.fuente.render(
                linea,
                True,
                self.blanco
            )

            pantalla.blit(
                render,
                (
                    self.ancho // 2 - render.get_width() // 2,
                    self.alto // 2 + 5 + i * 25
                )
            )

    @staticmethod
    def _envolver(texto, fuente, ancho):

        palabras = texto.split()
        lineas = []
        actual = ""

        for palabra in palabras:

            prueba = (
                palabra if not actual
                else actual + " " + palabra
            )

            if fuente.size(prueba)[0] <= ancho:
                actual = prueba
            else:
                if actual:
                    lineas.append(actual)
                actual = palabra

        if actual:
            lineas.append(actual)

        return lineas
