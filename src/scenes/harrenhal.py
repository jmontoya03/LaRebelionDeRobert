import pygame

class HarrenhalScene:

    def __init__(self, ancho, alto, ancho_mundo, suelo):

        # Dimensiones del escenario
        self.ancho = ancho
        self.alto = alto
        self.ancho_mundo = ancho_mundo
        self.suelo = suelo

        # Cargar el cielo
        self.capa_cielo = pygame.image.load(
            "assets/backgrounds/cielo.png"
        ).convert()

        # Cargar el castillo y las montañas
        self.capa_castillo = pygame.image.load(
            "assets/backgrounds/castillo.png"
        ).convert_alpha()

        # Cargar la vegetación
        imagen_vegetacion = pygame.image.load(
            "assets/backgrounds/primer_plano.png"
        ).convert_alpha()

        # Mantener la escala
        escala_vegetacion = 0.70

        nuevo_ancho = int(
            imagen_vegetacion.get_width() * escala_vegetacion
        )

        nuevo_alto = int(
            imagen_vegetacion.get_height() * escala_vegetacion
        )

        self.capa_delantera = pygame.transform.smoothscale(
            imagen_vegetacion,
            (nuevo_ancho, nuevo_alto)
        )
        
        #Elementos interactuables
        
        #Brandon Stark
        self.brandon = pygame.Rect(1350, 370, 45, 80)

        # Cargar sprite de Brandon Stark
        self.imagen_brandon = pygame.image.load(
            "assets/characters/brandon/idle/idle_01.png"
        ).convert_alpha()

        # Ajustar tamaño del personaje
        self.imagen_brandon = pygame.transform.smoothscale(
            self.imagen_brandon,
            (110, 145)
        )

        # Invertir a Brandon para que mire a la izquierda
        self.imagen_brandon = pygame.transform.flip(
            self.imagen_brandon,
            True,
            False
        )
        
                

    def dibujar(self, pantalla, camara_x):

        #Cielo
        pantalla.blit(
            self.capa_cielo,
            (0, 0),
            pygame.Rect(420, 0, self.ancho, self.alto)
        )

        # Parallax: cuanto más lejana la capa, más lento se mueve.
        # cielo (fijo) < castillo < vegetación < suelo (1.0)
        recorrido_camara = max(1, self.ancho_mundo - self.ancho)

        #Castillo y montañas (capa lejana: desplazamiento lento)
        offset_castillo = int(camara_x * 0.15)

        pantalla.blit(
            self.capa_castillo,
            (-offset_castillo, 0)
        )

        #Vegetación (capa cercana: recorre todo su ancho disponible)
        recorrido_delantera = max(
            0, self.capa_delantera.get_width() - self.ancho
        )

        offset_delantera = int(
            camara_x * recorrido_delantera / recorrido_camara
        )

        pos_y_delantera = 220

        pantalla.blit(
            self.capa_delantera,
            (-offset_delantera, pos_y_delantera)
        )

        #Suelo
        pygame.draw.rect(
            pantalla,
            (75, 72, 68),
            pygame.Rect(
                self.suelo.x - camara_x,
                self.suelo.y,
                self.suelo.width,
                self.suelo.height
            )
        )

        #Líneas decorativas del suelo
        for x in range(0, self.ancho_mundo, 100):

            pygame.draw.line(
                pantalla,
                (95, 90, 83),
                (x - camara_x, 470),
                (x - camara_x + 50, 470),
                2
            )

    def dibujar_interactuables(
        self,
        pantalla,
        camara_x
    ):

        # Dibujar sprite de Brandon Stark
        posicion_brandon = self.imagen_brandon.get_rect()

        # Alinear sus pies con el suelo
        posicion_brandon.midbottom = self.brandon.midbottom

        # Aplicar desplazamiento de cámara
        posicion_brandon.x -= camara_x

        pantalla.blit(
            self.imagen_brandon,
            posicion_brandon
        )
