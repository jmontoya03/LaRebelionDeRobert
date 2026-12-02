"""Menú principal y selección de capítulos controlados con el ratón."""
from pathlib import Path
import pygame

RAIZ = Path(__file__).resolve().parents[2]
ORO = (220,185,120)
BLANCO = (238,230,214)


class MenuPrincipal:
    def __init__(self, ancho=960, alto=540):
        self.ancho, self.alto = ancho, alto
        self.titulo = pygame.font.SysFont('Georgia',36,bold=True)
        self.subtitulo = pygame.font.SysFont('Georgia',18)
        self.fuente = pygame.font.SysFont('Georgia',20)
        self.pequena = pygame.font.SysFont('Arial',15)
        ruta = RAIZ/'assets/backgrounds/menu/fondo_menu.png'
        self.fondo = pygame.Surface((ancho,alto))
        self.fondo.fill((25,30,38))
        if ruta.is_file():
            self.fondo = pygame.transform.smoothscale(pygame.image.load(str(ruta)).convert(),(ancho,alto))
        self.opciones = [
            ('continuar','Continuar campaña'),
            ('nueva','Nueva partida'),
            ('capitulos','Selección de capítulos'),
            ('codice','Códice'),
            ('salir','Salir'),
        ]
        self.botones = {accion:pygame.Rect(48,218+i*48,360,40)
                        for i,(accion,_) in enumerate(self.opciones)}
        self.capitulos = [pygame.Rect(58,108+i*42,ancho-116,36) for i in range(8)]
        self.volver = pygame.Rect(58,alto-58,190,36)
        self._mano = None

    def _cursor(self,mano):
        if self._mano == mano:return
        try:pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND if mano else pygame.SYSTEM_CURSOR_ARROW)
        except pygame.error:pass
        self._mano = mano

    def restaurar_cursor(self):
        self._cursor(False)

    def accion_principal(self,pos):
        return next((a for a,r in self.botones.items() if r.collidepoint(pos)),None)

    def accion_capitulos(self,pos,gestor):
        if self.volver.collidepoint(pos):return 'volver'
        return next((i for i,r in enumerate(self.capitulos)
                     if r.collidepoint(pos) and gestor.esta_disponible(i)),None)

    def _boton(self,pantalla,rect,texto,hover=False,disponible=True):
        panel=pygame.Surface(rect.size,pygame.SRCALPHA)
        panel.fill((67,52,30,230) if hover else (15,19,25,215))
        color=ORO if hover else ((145,123,85) if disponible else (75,75,78))
        pygame.draw.rect(panel,color,panel.get_rect(),1,border_radius=4)
        fuente=self.fuente
        im=fuente.render(texto,True,ORO if hover else BLANCO if disponible else (125,125,130))
        if im.get_width()>rect.width-35:
            factor=(rect.width-35)/im.get_width()
            im=pygame.transform.smoothscale(im,(round(im.get_width()*factor),round(im.get_height()*factor)))
        panel.blit(im,(18,(rect.height-im.get_height())//2))
        if hover:pygame.draw.line(panel,ORO,(2,5),(2,rect.height-5),3)
        pantalla.blit(panel,rect)

    def _aviso(self,pantalla,aviso,y):
        if not aviso:return
        # Ajustar avisos largos para que nunca salgan de la ventana.
        palabras=aviso.split();lineas=[];linea=''
        for p in palabras:
            prueba=(linea+' '+p).strip()
            if linea and self.pequena.size(prueba)[0]>self.ancho-110:
                lineas.append(linea);linea=p
            else:linea=prueba
        lineas.append(linea)
        for i,l in enumerate(lineas[:2]):
            im=self.pequena.render(l,True,ORO);pantalla.blit(im,(48,y+i*18))

    def dibujar(self,pantalla,aviso=''):
        pantalla.blit(self.fondo,(0,0))
        # Velo para leer el menú sin cubrir a Robert en el extremo derecho.
        velo=pygame.Surface((470,self.alto),pygame.SRCALPHA)
        for x in range(470):pygame.draw.line(velo,(8,12,18,round(175*(1-x/470))),(x,0),(x,self.alto))
        pantalla.blit(velo,(0,0))
        for texto,y in [('LA REBELIÓN',65),('DE ROBERT',107)]:
            pantalla.blit(self.titulo.render(texto,True,ORO),(48,y))
        pantalla.blit(self.subtitulo.render('Canción de Sangre y Ceniza',True,BLANCO),(50,161))
        pygame.draw.line(pantalla,(150,124,77),(50,197),(408,197))
        pos=getattr(self, "posicion_raton", pygame.mouse.get_pos)();mano=False
        for accion,texto in self.opciones:
            r=self.botones[accion];hover=r.collidepoint(pos);mano|=hover
            self._boton(pantalla,r,texto,hover)
        self._cursor(mano)
        self._aviso(pantalla,aviso,self.alto-60)
        if not aviso:pantalla.blit(self.pequena.render('Selecciona una opción con el cursor',True,(183,184,186)),(50,self.alto-35))

    def dibujar_capitulos(self,pantalla,gestor,aviso=''):
        pantalla.blit(self.fondo,(0,0))
        velo=pygame.Surface((self.ancho,self.alto),pygame.SRCALPHA);velo.fill((10,14,20,205));pantalla.blit(velo,(0,0))
        pantalla.blit(self.titulo.render('CAPÍTULOS DE LA CAMPAÑA',True,ORO),(58,35))
        nota='Selecciona un capítulo con el cursor'
        if gestor.modo_desarrollo:nota+=' · Modo de desarrollo'
        pantalla.blit(self.pequena.render(nota,True,BLANCO),(60,83))
        pos=getattr(self, "posicion_raton", pygame.mouse.get_pos)();mano=False
        romanos=('I','II','III','IV','V','VI','VII')
        for i,nombre in enumerate(gestor.capitulos):
            r=self.capitulos[i];disponible=gestor.esta_disponible(i)
            hover=disponible and r.collidepoint(pos);mano|=hover
            etiqueta=('Epílogo — ' if i==7 else romanos[i]+' — ')+nombre
            self._boton(pantalla,r,etiqueta+'   ·   '+gestor.estado_capitulo(i),hover,disponible)
        hover=self.volver.collidepoint(pos);mano|=hover
        self._boton(pantalla,self.volver,'Volver al menú',hover)
        self._cursor(mano)
        self._aviso(pantalla,aviso,452)
