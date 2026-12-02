"""Códice de consulta libre con categorías, búsqueda y selección directa."""
from pathlib import Path
import unicodedata
import pygame
from src.data.codex_config import CATEGORIAS, ENTRADAS

RAIZ = Path(__file__).resolve().parents[2]
ORO = (220,185,120)
BLANCO = (238,230,214)
GRIS = (174,177,183)


def normalizar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD',texto.casefold())
                   if unicodedata.category(c) != 'Mn')


class CodexSystem:
    def __init__(self):
        self.activo = False
        self.entradas = ENTRADAS
        self.categoria = CATEGORIAS[0][0]
        self.indice = 0
        self.busqueda = ''
        self.editando = False
        self.desplazamiento = 0
        self.scroll_texto = 0
        self.seleccion_por_categoria = {}
        self.titulo = pygame.font.SysFont('Georgia',26,bold=True)
        self.fuente = pygame.font.SysFont('Georgia',17)
        self.pequena = pygame.font.SysFont('Arial',15)
        self.encabezado = pygame.font.SysFont('Georgia',18,bold=True)
        self._sprites = {}
        self._layout((960,540))

    def _layout(self,tamano):
        w,h=tamano
        self.marco=pygame.Rect(18,16,w-36,h-32)
        self.cerrar=pygame.Rect(w-57,27,26,26)
        cantidad=len(CATEGORIAS)
        self.pestanas=[pygame.Rect(32+i*((w-64)//cantidad),76,(w-64)//cantidad-8,34) for i in range(cantidad)]
        self.buscador=pygame.Rect(32,122,w-64,32)
        self.limpiar=pygame.Rect(w-61,123,27,30)
        self.lista=pygame.Rect(32,166,265,h-236)
        self.ficha=pygame.Rect(313,166,w-345,h-236)
        self.filas=max(1,self.lista.height//32)

    @property
    def visibles(self):
        consulta=normalizar(self.busqueda)
        return [e for e in self.entradas if e['categoria']==self.categoria and
                (not consulta or consulta in normalizar(e['titulo']+' '+e['subtitulo']+' '+
                 ' '.join(t+' '+v for t,v in e['secciones'])))]

    @property
    def entrada(self):
        datos=self.visibles
        return datos[min(self.indice,len(datos)-1)] if datos else None

    def alternar(self):
        self.activo=not self.activo
        self.editando=False

    def seleccionar_categoria(self,categoria):
        if categoria not in dict(CATEGORIAS):return
        self.seleccion_por_categoria[self.categoria]=self.indice
        self.categoria=categoria
        self.indice=self.seleccion_por_categoria.get(categoria,0)
        self.desplazamiento=self.scroll_texto=0
        self._ajustar()

    def _ajustar(self):
        n=len(self.visibles)
        self.indice=max(0,min(self.indice,max(0,n-1)))
        self.desplazamiento=max(0,min(self.desplazamiento,max(0,n-self.filas)))
        if self.indice<self.desplazamiento:self.desplazamiento=self.indice
        if self.indice>=self.desplazamiento+self.filas:
            self.desplazamiento=self.indice-self.filas+1

    def seleccionar(self,indice):
        if not self.visibles:return
        self.indice=max(0,min(indice,len(self.visibles)-1))
        self.scroll_texto=0
        self._ajustar()

    def siguiente(self):
        if self.visibles:self.seleccionar((self.indice+1)%len(self.visibles))

    def anterior(self):
        if self.visibles:self.seleccionar((self.indice-1)%len(self.visibles))

    def _filtrar(self):
        self.indice=self.desplazamiento=self.scroll_texto=0

    def manejar_evento(self,evento):
        if not self.activo:return
        if evento.type==pygame.KEYDOWN:
            k=evento.key
            if k in (pygame.K_TAB,pygame.K_ESCAPE):
                if self.editando and k==pygame.K_ESCAPE:self.editando=False
                else:self.activo=False;self.editando=False
                return
            if self.editando:
                if k==pygame.K_RETURN:self.editando=False
                elif k==pygame.K_BACKSPACE:self.busqueda=self.busqueda[:-1];self._filtrar()
                elif k==pygame.K_DELETE:self.busqueda='';self._filtrar()
                elif getattr(evento,'unicode','').isprintable() and len(self.busqueda)<60:
                    self.busqueda+=evento.unicode;self._filtrar()
                return
            if pygame.K_1 <= k < pygame.K_1+len(CATEGORIAS):
                self.seleccionar_categoria(CATEGORIAS[k-pygame.K_1][0])
            elif k in (pygame.K_LEFT,pygame.K_RIGHT):
                i=[c for c,_ in CATEGORIAS].index(self.categoria)
                self.seleccionar_categoria(CATEGORIAS[(i+(1 if k==pygame.K_RIGHT else -1))%len(CATEGORIAS)][0])
            elif k==pygame.K_DOWN:self.siguiente()
            elif k==pygame.K_UP:self.anterior()
            elif k==pygame.K_HOME:self.seleccionar(0)
            elif k==pygame.K_END:self.seleccionar(len(self.visibles)-1)
            elif k==pygame.K_PAGEDOWN:self.scroll_texto+=self.ficha.height-30
            elif k==pygame.K_PAGEUP:self.scroll_texto=max(0,self.scroll_texto-self.ficha.height+30)
            elif k in (pygame.K_SLASH,pygame.K_f):self.editando=True
        elif evento.type==pygame.MOUSEBUTTONDOWN and evento.button==1:
            pos=evento.pos
            if self.cerrar.collidepoint(pos):self.activo=False;return
            for i,r in enumerate(self.pestanas):
                if r.collidepoint(pos):self.seleccionar_categoria(CATEGORIAS[i][0]);self.editando=False;return
            if self.limpiar.collidepoint(pos):self.busqueda='';self._filtrar();return
            self.editando=self.buscador.collidepoint(pos)
            if self.lista.collidepoint(pos):
                indice=self.desplazamiento+(pos[1]-self.lista.y)//32
                if indice<len(self.visibles):self.seleccionar(indice)
        elif evento.type==pygame.MOUSEWHEEL:
            if self.lista.collidepoint(getattr(self, "posicion_raton", pygame.mouse.get_pos)()):
                self.desplazamiento=max(0,min(self.desplazamiento-evento.y*3,max(0,len(self.visibles)-self.filas)))
            else:self.scroll_texto=max(0,self.scroll_texto-evento.y*42)

    def _lineas(self,texto,fuente,ancho):
        resultado=[]
        for parrafo in texto.split('\n'):
            actual=''
            for palabra in parrafo.split():
                candidato=(actual+' '+palabra).strip()
                if actual and fuente.size(candidato)[0]>ancho:
                    resultado.append(actual);actual=palabra
                else:actual=candidato
            resultado.append(actual)
        return resultado

    def _recortar(self,texto,fuente,ancho):
        if fuente.size(texto)[0]<=ancho:return texto
        while texto and fuente.size(texto+'…')[0]>ancho:texto=texto[:-1]
        return texto+'…'

    def _retrato(self,entrada):
        # Los castillos se consultan sólo como texto.
        if entrada['categoria']=='lugares':return None
        ruta=entrada.get('imagen') or entrada.get('sprite')
        if not ruta:return None
        if ruta not in self._sprites:
            archivo=RAIZ/ruta
            if not archivo.exists() and entrada.get('sprite')==ruta:
                archivo=archivo.parent.parent/'combat/idle/idle_01.png'
            im=None
            if archivo.exists():
                original=pygame.image.load(str(archivo)).convert_alpha()
                caja=original.get_bounding_rect(min_alpha=80)
                if caja.width and caja.height:
                    # Mostrar el sprite completo, sin inventar retratos ni regenerar arte.
                    original=original.subsurface(caja)
                    limite_ancho=130 if entrada['categoria']=='casas' else 110
                    factor=min(limite_ancho/caja.width,160/caja.height)
                    im=pygame.transform.smoothscale(original,(max(1,round(caja.width*factor)),max(1,round(caja.height*factor))))
            self._sprites[ruta]=im
        return self._sprites[ruta]

    def dibujar(self,pantalla):
        if not self.activo:return
        self._layout(pantalla.get_size())
        pantalla.fill((15,18,24))
        pygame.draw.rect(pantalla,(25,30,38),self.marco,border_radius=6)
        pygame.draw.rect(pantalla,(170,145,100),self.marco,2,border_radius=6)
        pantalla.blit(self.titulo.render('CÓDICE DE PONIENTE',True,ORO),(34,30))
        pantalla.blit(self.pequena.render('Consulta libre: todas las fichas están disponibles',True,GRIS),(365,42))
        pygame.draw.rect(pantalla,(48,42,36),self.cerrar,border_radius=4)
        pantalla.blit(self.encabezado.render('×',True,ORO),(self.cerrar.x+6,self.cerrar.y))
        for (cat,nombre),r in zip(CATEGORIAS,self.pestanas):
            activo=cat==self.categoria
            pygame.draw.rect(pantalla,(63,54,39) if activo else (32,37,45),r,border_radius=4)
            pygame.draw.rect(pantalla,ORO if activo else (90,83,68),r,1,border_radius=4)
            im=self.encabezado.render(nombre,True,ORO if activo else BLANCO)
            pantalla.blit(im,im.get_rect(center=r.center))
        pygame.draw.rect(pantalla,(17,21,28),self.buscador,border_radius=4)
        pygame.draw.rect(pantalla,ORO if self.editando else (100,90,73),self.buscador,1,border_radius=4)
        texto=self.busqueda+('|' if self.editando else '') if self.busqueda or self.editando else 'Buscar en esta categoría… (F)'
        pantalla.blit(self.pequena.render(texto,True,BLANCO if self.busqueda or self.editando else GRIS),(43,130))
        pantalla.blit(self.pequena.render('×',True,ORO),(self.limpiar.x+9,130))
        for r in (self.lista,self.ficha):
            pygame.draw.rect(pantalla,(19,23,29),r,border_radius=4)
            pygame.draw.rect(pantalla,(86,78,62),r,1,border_radius=4)
        datos=self.visibles
        self.indice=max(0,min(self.indice,max(0,len(datos)-1)))
        old_clip=pantalla.get_clip();pantalla.set_clip(self.lista.inflate(-2,-2))
        for j,e in enumerate(datos[self.desplazamiento:self.desplazamiento+self.filas]):
            i=self.desplazamiento+j;y=self.lista.y+32*j
            if i==self.indice:pygame.draw.rect(pantalla,(67,56,37),(self.lista.x+2,y+1,self.lista.width-4,31))
            t=self._recortar(e['titulo'],self.fuente,self.lista.width-25)
            pantalla.blit(self.fuente.render(t,True,ORO if i==self.indice else BLANCO),(self.lista.x+10,y+7))
        pantalla.set_clip(old_clip)
        if len(datos)>self.filas:
            alto=max(16,self.lista.height*self.filas//len(datos))
            y=self.lista.y+(self.lista.height-alto)*self.desplazamiento//max(1,len(datos)-self.filas)
            pygame.draw.rect(pantalla,(160,134,88),(self.lista.right-5,y,3,alto))
        e=self.entrada
        if e:
            contenido=[]
            retrato=self._retrato(e)
            ancho=self.ficha.width-30
            titulo=self._lineas(e['titulo'],self.titulo,ancho-((145 if e['categoria']=='casas' else 125) if retrato else 0))
            sub=self._lineas(e['subtitulo'],self.pequena,ancho-((145 if e['categoria']=='casas' else 125) if retrato else 0))
            y=14
            for linea in titulo:contenido.append((linea,self.titulo,ORO,y));y+=32
            for linea in sub:contenido.append((linea,self.pequena,GRIS,y));y+=20
            y=max(y+20,188 if retrato else 95)
            for nombre,texto in e['secciones']:
                contenido.append((nombre,self.encabezado,ORO,y));y+=27
                for linea in self._lineas(texto,self.fuente,ancho):
                    contenido.append((linea,self.fuente,BLANCO,y));y+=24
                y+=16
            max_scroll=max(0,y-self.ficha.height+12)
            self.scroll_texto=max(0,min(self.scroll_texto,max_scroll))
            pantalla.set_clip(self.ficha.inflate(-2,-2))
            for linea,fuente,color,sy in contenido:
                pantalla.blit(fuente.render(linea,True,color),(self.ficha.x+14,self.ficha.y+sy-self.scroll_texto))
            if retrato:pantalla.blit(retrato,(self.ficha.right-retrato.get_width()-16,self.ficha.y+12-self.scroll_texto))
            pantalla.set_clip(old_clip)
            if max_scroll:
                alto=max(20,self.ficha.height*self.ficha.height//(y+12))
                sy=self.ficha.y+round((self.ficha.height-alto)*self.scroll_texto/max_scroll)
                pygame.draw.rect(pantalla,ORO,(self.ficha.right-5,sy,3,alto))
        else:
            pantalla.blit(self.fuente.render('No hay coincidencias. Borra o cambia la búsqueda.',True,GRIS),(self.ficha.x+14,self.ficha.y+18))
        pie=f'{len(datos)} fichas · Clic: seleccionar · ←/→ o 1–4: categoría · ↑/↓: ficha'
        pantalla.blit(self.pequena.render(pie,True,GRIS),(34,pantalla.get_height()-56))
        pantalla.blit(self.pequena.render('Rueda: desplazar · RePág/AvPág: lectura · TAB / ESC: cerrar',True,GRIS),(34,pantalla.get_height()-36))
