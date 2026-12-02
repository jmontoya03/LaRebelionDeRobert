import pygame

class DialogueSystem:
    
    def __init__(self):
        self.activo = False
        self.lineas = []
        self.indice = 0
        
        self.fuente_nombre = pygame.font.SysFont("Arial", 25, bold=True)
        self.fuente_texto = pygame.font.SysFont("Arial", 23)
        
    def iniciar(self, lineas):
        self.lineas = lineas
        self.indice = 0
        self.activo = len(lineas) > 0
        
    def avanzar(self):
        if not self.activo:
            return
        
        self.indice += 1
        
        if self.indice >= len(self.lineas):
            self.activo = False
            self.lineas = []
            self.indice = 0
            
    def dibujar(self, pantalla):
        if not self.activo:
            return
        
        ancho, alto = pantalla.get_size()
        
        #Caja de dialogo
        caja = pygame.Rect(
            40, alto - 155,
            ancho - 80, 125
        )
        
        pygame.draw.rect(
            pantalla, (25, 30, 38), caja,
            border_radius=10
        )
        
        pygame.draw.rect(
            pantalla, (170, 145, 100),
            caja, 2, border_radius=10
        )
        
        #Datos de la conversación
        nombre, texto = self.lineas[self.indice]
        
        etiqueta = self.fuente_nombre.render(
            nombre, True, (220, 185, 120)
        )
        
        mensaje = self.fuente_texto.render(
            texto, True, (240, 240, 240)
        )
        
        pantalla.blit(etiqueta, (caja.x + 20, caja.y + 15))
        pantalla.blit(mensaje, (caja.x + 20, caja.y + 58))
        
        ayuda = pygame.font.SysFont("Arial", 17).render(
            "ENTER para continuar",
            True,
            (180, 180, 180)
        )
        
        pantalla.blit(
            ayuda,
            (caja.right - ayuda.get_width() - 15, caja.bottom - 25)
        )
