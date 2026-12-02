import pygame

class BanqueteScene:

    def __init__(self, ancho, alto):

        self.ancho = ancho
        self.alto = alto

        # Fondo arquitectonico del gran salon
        self.fondo = pygame.image.load(
            "assets/backgrounds/banquete/fondo.png"
        ).convert()

        self.fondo = pygame.transform.smoothscale(
            self.fondo,
            (self.ancho, self.alto)
        )


        # Colores del gran salón
        self.piedra = (48, 46, 49)
        self.suelo = (77, 68, 59)
        self.dorado = (190, 151, 84)
        self.madera = (78, 49, 35)
        self.llama = (235, 154, 63)

        self.fuente = pygame.font.SysFont(
            "Georgia", 28, bold=True
        )

        self.fuente_ayuda = pygame.font.SysFont(
            "Arial", 21
        )
        
        # Suelo del salón
        self.suelo_colision = pygame.Rect(
            0, 510, ancho, 30
        )

        # Personajes del banquete
        self.lyanna = pygame.Rect(
            360, 430, 40, 80
        )
        
        # Cargar sprite de Lyanna Stark
        self.imagen_lyanna = pygame.image.load(
            "assets/characters/lyanna/idle/idle_01.png"
        ).convert_alpha()

        # Ajustar tamaño para el banquete
        self.imagen_lyanna = pygame.transform.smoothscale(
            self.imagen_lyanna,
            (100, 135)
        )
        
        # Orientar a Lyanna hacia la izquierda
        self.imagen_lyanna = pygame.transform.flip(
            self.imagen_lyanna,
            True,
            False
        )

        self.robert = pygame.Rect(
            700, 430, 45, 80
        )

        # Cargar sprite de Robert Baratheon
        self.imagen_robert = pygame.image.load(
            "assets/characters/robert/idle/idle_01.png"
        ).convert_alpha()

        # Ajustar tamaño del sprite
        self.imagen_robert = pygame.transform.smoothscale(
            self.imagen_robert,
            (115, 145)
        )

        # Invertir horizontalmente para mirar a la izquierda
        self.imagen_robert = pygame.transform.flip(
            self.imagen_robert,
            True,
            False
        )
        
        # Rhaegar Targaryen
        self.rhaegar = pygame.Rect(
            530, 430, 45, 80
        )

        # Cargar sprite de Rhaegar Targaryen
        self.imagen_rhaegar = pygame.image.load(
            "assets/characters/rhaegar/idle/idle_01.png"
        ).convert_alpha()

        # Ajustar tamaño del personaje
        self.imagen_rhaegar = pygame.transform.smoothscale(
            self.imagen_rhaegar,
            (105, 140)
        )

        # Control de la escena musical
        self.actuacion_rhaegar = False

        # Transición automática hacia las justas
        self.transicion_justas = False
        self.tiempo_transicion = 0.0
        self.duracion_transicion = 2.0

        # Registro de conversaciones
        self.hablo_lyanna = False
        self.hablo_robert = False

    def dibujar_fondo(self, pantalla):

        # Capa 1: arquitectura y suelo
        pantalla.blit(self.fondo, (0, 0))



    def dibujar(self, pantalla):

        self.dibujar_fondo(pantalla)
        
        # Dibujar sprite de Lyanna Stark
        posicion_lyanna = self.imagen_lyanna.get_rect()

        # Centrar la imagen respecto a su colisión
        posicion_lyanna.midbottom = self.lyanna.midbottom

        pantalla.blit(
            self.imagen_lyanna,
            posicion_lyanna
        )

        # Dibujar sprite de Robert Baratheon
        posicion_robert = self.imagen_robert.get_rect()

        # Centrar el sprite y alinear sus pies con el suelo
        posicion_robert.midbottom = self.robert.midbottom

        pantalla.blit(
            self.imagen_robert,
            posicion_robert
        )

        
         # Dibujar sprite de Rhaegar Targaryen
        posicion_rhaegar = self.imagen_rhaegar.get_rect()

        posicion_rhaegar.midbottom = self.rhaegar.midbottom

        pantalla.blit(
            self.imagen_rhaegar,
            posicion_rhaegar
        )

    def obtener_objetivos(self):

        return [
            "Habla con Lyanna Stark",
            "Habla con Robert Baratheon",
            "Escucha la actuación de Rhaegar"
        ]

    def obtener_paso_actual(self):

        if not self.hablo_lyanna:
            return 0

        if not self.hablo_robert:
            return 1

        if not self.actuacion_rhaegar:
            return 2

        return 3

    def obtener_personaje_objetivo(self):

        paso = self.obtener_paso_actual()

        if paso == 0:
            return self.lyanna

        elif paso == 1:
            return self.robert

        elif paso == 2:
            return self.rhaegar

        return None


    def actualizar_transicion(self, dt, dialogo_activo):

        # Esperar a que termine la actuación musical
        if not self.actuacion_rhaegar:
            return False

        if dialogo_activo:
            return False

        # Iniciar la transición
        self.transicion_justas = True

        self.tiempo_transicion += dt

        # Comprobar si debe comenzar el torneo
        return (
            self.tiempo_transicion
            >= self.duracion_transicion
        )
        
    def reiniciar(self):

        self.hablo_lyanna = False
        self.hablo_robert = False
        self.actuacion_rhaegar = False

        self.transicion_justas = False
        self.tiempo_transicion = 0.0
