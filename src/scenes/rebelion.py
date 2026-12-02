import os
import pygame


class RebelionScene:
    """
    Secuencias narrativas de las escenas 1, 2, 3, 6 y 8 del guion aprobado.
    Los fondos se cargan bajo demanda desde assets/backgrounds/capitulo_02.
    """

    BASE = "assets/backgrounds/capitulo_02/"

    FONDOS = {
        "desaparicion": BASE + "desaparicion_lyanna.png",
        "fortaleza": BASE + "fortaleza_roja.png",
        "arresto": BASE + "arresto_brandon.png",
        "orden_aerys": BASE + "ejecucion_stark/orden_aerys.png",
        "juicio": BASE + "ejecucion_stark/juicio_rickard.png",
        "ejecucion": BASE + "ejecucion_stark/ejecucion_rickard.png",
        "brandon": BASE + "ejecucion_stark/desesperacion_brandon.png",
        "jaime": BASE + "ejecucion_stark/jaime_testigo.png",
        "invernalia": BASE + "regreso_invernalia.png",
        "bastion": BASE + "bastion_tormentas.png",
        "vado": BASE + "vado_ceniza.png",
        # Este fondo representa la ciudad de Septo de Piedra.
        "septo_ciudad": BASE + "septo_de_piedra.png",
    }

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.cache_fondos = {}
        self.fuente_titulo = pygame.font.SysFont("Georgia", 27, bold=True)
        self.fuente_nombre = pygame.font.SysFont("Georgia", 19, bold=True)
        self.fuente_texto = pygame.font.SysFont("Georgia", 19)
        self.fuente_ayuda = pygame.font.SysFont("Arial", 14)
        self.dorado = (220, 185, 120)
        self.blanco = (240, 235, 225)
        self.gris = (190, 188, 180)
        self.secuencia = []
        self.indice = 0
        self.tiempo = 0.0
        self.terminada = False
        self.tiempo_total = 0.0
        self.auto = False
        self.titulo_secuencia = ""

    def iniciar(self, nombre):
        self.indice = 0
        self.tiempo = 0.0
        self.tiempo_total = 0.0
        self.terminada = False
        self.titulo_secuencia = nombre

        if nombre == "escena1":
            self.auto = True
            self.secuencia = [
                self._beat("desaparicion", "LA DESAPARICIÓN DE LA ROSA",
                           "Narrador", "Los meses transcurrieron tras el torneo de Harrenhal.", 3.0),
                self._beat("desaparicion", "LA DESAPARICIÓN DE LA ROSA",
                           "Narrador", "El invierno había dejado paso a una primavera engañosa.", 3.0),
                self._beat("desaparicion", "LA DESAPARICIÓN DE LA ROSA",
                           "Narrador", "Entonces llegó una noticia que sacudiría los Siete Reinos.", 3.0),
                self._beat("desaparicion", "LA DESAPARICIÓN DE LA ROSA",
                           "Narrador", "Lyanna Stark había desaparecido. Todas las sospechas señalaban al príncipe Rhaegar Targaryen.", 3.0),
            ]

        elif nombre == "escena2":
            self.auto = False
            self.secuencia = [
                self._beat("fortaleza", "LA IRA DEL LOBO", "Brandon Stark",
                           "¡Que salga Rhaegar Targaryen! ¡Exijo que responda por mi hermana!"),
                self._beat("fortaleza", "LA IRA DEL LOBO", "Guardia real",
                           "El príncipe no se encuentra aquí."),
                self._beat("fortaleza", "LA IRA DEL LOBO", "Brandon Stark",
                           "Entonces que el rey escuche mis palabras. No abandonaré este lugar sin respuestas."),
                self._beat("fortaleza", "LA IRA DEL LOBO", "Aerys II",
                           "¿Un lobo viene a amenazar a un dragón en su propia casa?"),
                self._beat("fortaleza", "LA IRA DEL LOBO", "Brandon Stark",
                           "He venido a exigir justicia."),
                self._beat("fortaleza", "LA IRA DEL LOBO", "Aerys II",
                           "Habéis pronunciado vuestra propia condena. ¡Arrestadlos!"),
                self._beat("arresto", "LA IRA DEL LOBO", "Narrador",
                           "Dos guardias avanzaron hacia Brandon. El heredero de Invernalia y sus compañeros fueron apresados."),
                self._beat(None, "LA IRA DEL LOBO", "Narrador",
                           "Brandon Stark fue acusado de traición. El rey ordenó que su padre acudiera a la capital para responder por los actos de su hijo."),
            ]

        elif nombre == "escena3":
            self.auto = False
            self.secuencia = [
                self._beat("juicio", "EL JUICIO DEL REY LOCO", "Rickard Stark",
                           "Exijo el derecho a defender mi honor mediante un juicio por combate."),
                self._beat("juicio", "EL JUICIO DEL REY LOCO", "Aerys II",
                           "Tendréis vuestro juicio, lord Stark."),
                self._beat("orden_aerys", "EL JUICIO DEL REY LOCO", "Aerys II",
                           "El fuego será el campeón de mi casa."),
                self._beat("brandon", "EL JUICIO DEL REY LOCO", "Brandon Stark",
                           "¡Padre! ¡No!"),
                self._beat("ejecucion", "EL JUICIO DEL REY LOCO", "Narrador",
                           "Rickard Stark fue consumido por las llamas ante los ojos de su hijo. La ejecución se cumplió frente a la corte."),
                self._beat("brandon", "EL JUICIO DEL REY LOCO", "Narrador",
                           "Brandon forcejeó para alcanzar la espada, pero la cadena se tensó alrededor de su cuello. Murió asfixiado."),
                self._beat("jaime", "EL JUICIO DEL REY LOCO", "Narrador",
                           "Jaime Lannister presenció la ejecución. Aquel día, la Casa Stark perdió a su señor y a su heredero."),
            ]

        elif nombre == "escena6":
            self.auto = True
            self.secuencia = [
                self._beat("invernalia", "LOS CAMINOS SE SEPARAN", "Narrador",
                           "La victoria abrió el camino para los rebeldes.", 6.0),
                self._beat("invernalia", "LOS CAMINOS SE SEPARAN", "Narrador",
                           "Eddard Stark regresó al Norte, donde asumiría el deber que su padre y su hermano habían dejado.", 6.0),
                self._beat("bastion", "LOS CAMINOS SE SEPARAN", "Narrador",
                           "Robert marchó hacia sus tierras.", 6.0),
                self._beat("bastion", "LOS CAMINOS SE SEPARAN", "Narrador",
                           "Pronto, miles de hombres responderían a sus estandartes.", 6.0),
            ]

        elif nombre == "escena8":
            self.auto = True
            self.secuencia = [
                self._beat("vado", "LA DERROTA EN VADO CENIZA", "Narrador",
                           "Pero incluso los guerreros más poderosos pueden ser derrotados.", 6.0),
                self._beat("vado", "LA DERROTA EN VADO CENIZA", "Narrador",
                           "En Vado Ceniza, las fuerzas realistas de Randyll Tarly detuvieron el avance de Robert.", 6.0),
                self._beat("vado", "LA DERROTA EN VADO CENIZA", "Narrador",
                           "Separado de sus aliados, Robert se vio obligado a retirarse.", 6.0),
                self._beat("septo_ciudad", "SEPTO DE PIEDRA", "Narrador",
                           "Buscó refugio en la ciudad de Septo de Piedra. Las fuerzas del rey se acercaban.", 6.0),
                self._beat(None, "CAPÍTULO II COMPLETADO", "Narrador",
                           "El comienzo de la Rebelión. Próximo capítulo: La Batalla de las Campanas.", 6.0),
            ]
        else:
            self.secuencia = []
            self.terminada = True

    @staticmethod
    def _beat(fondo, titulo, personaje, texto, duracion=None):
        return {
            "fondo": fondo,
            "titulo": titulo,
            "personaje": personaje,
            "texto": texto,
            "duracion": duracion,
        }

    def _obtener_fondo(self, clave):
        if clave is None:
            return None
        if clave not in self.cache_fondos:
            ruta = self.FONDOS[clave]
            if not os.path.isfile(ruta):
                self.cache_fondos[clave] = None
            else:
                try:
                    self.cache_fondos[clave] = pygame.image.load(ruta).convert()
                except (pygame.error, OSError):
                    self.cache_fondos[clave] = None
        return self.cache_fondos[clave]

    def manejar_evento(self, evento):
        if evento.type == pygame.KEYDOWN and evento.key in (
            pygame.K_RETURN, pygame.K_SPACE
        ):
            self._siguiente()

    def _siguiente(self):
        self.indice += 1
        self.tiempo = 0.0
        if self.indice >= len(self.secuencia):
            self.terminada = True

    def actualizar(self, dt):
        if self.terminada or not self.secuencia:
            return

        beat = self.secuencia[self.indice]
        self.tiempo += dt
        self.tiempo_total += dt

        if self.auto and beat["duracion"] is not None:
            if self.tiempo >= beat["duracion"]:
                self._siguiente()

    def dibujar(self, pantalla):
        pantalla.fill((12, 14, 19))
        if not self.secuencia:
            return

        beat = self.secuencia[min(self.indice, len(self.secuencia) - 1)]
        fondo = self._obtener_fondo(beat["fondo"])

        if fondo:
            if fondo.get_width() > self.ancho:
                max_pan = fondo.get_width() - self.ancho
                pan = min(max_pan, int(self.tiempo * 22))
                pantalla.blit(fondo, (-pan, 0))
            else:
                pantalla.blit(fondo, (0, 0))

        titulo = self.fuente_titulo.render(beat["titulo"], True, self.dorado)
        pantalla.blit(titulo, ((self.ancho - titulo.get_width()) // 2, 28))

        self._dibujar_dialogo(
            pantalla, beat["personaje"], beat["texto"]
        )

        if not self.auto:
            ayuda = self.fuente_ayuda.render(
                "ENTER / ESPACIO · Continuar", True, self.gris
            )
            pantalla.blit(ayuda, (self.ancho - ayuda.get_width() - 24, self.alto - 18))
        else:
            ayuda = self.fuente_ayuda.render(
                "ENTER / ESPACIO · Avanzar", True, self.gris
            )
            pantalla.blit(ayuda, (self.ancho - ayuda.get_width() - 24, self.alto - 18))

    def _dibujar_dialogo(self, pantalla, personaje, texto):
        panel = pygame.Surface((self.ancho - 48, 132), pygame.SRCALPHA)
        pygame.draw.rect(panel, (12, 14, 19, 225), panel.get_rect(), border_radius=8)
        pygame.draw.rect(panel, (190, 155, 91, 220), panel.get_rect(), 2, border_radius=8)

        if personaje:
            nombre = self.fuente_nombre.render(personaje, True, self.dorado)
            panel.blit(nombre, (18, 12))

        lineas = self._ajustar(texto, self.fuente_texto, self.ancho - 90)
        for i, linea in enumerate(lineas[:3]):
            render = self.fuente_texto.render(linea, True, self.blanco)
            panel.blit(render, (18, 45 + i * 24))

        pantalla.blit(panel, (24, self.alto - 150))

    @staticmethod
    def _ajustar(texto, fuente, ancho):
        palabras = texto.split()
        lineas = []
        actual = ""
        for palabra in palabras:
            prueba = palabra if not actual else actual + " " + palabra
            if fuente.size(prueba)[0] <= ancho:
                actual = prueba
            else:
                if actual:
                    lineas.append(actual)
                actual = palabra
        if actual:
            lineas.append(actual)
        return lineas
