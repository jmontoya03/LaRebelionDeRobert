"""La Torre de la Alegría: exploración, dos duelos y desenlace del guion."""
from pathlib import Path
import pygame
from src.entities.fighter import Fighter
from src.systems.hud import HUDSystem
from src.systems.tutorial import TutorialSystem
from src.scenes.capitulo5 import Capitulo5Scene, ORO, BLANCO
from src.scenes.capitulo6 import Recursos, Capitulo6Scene

from src.data.capitulo7_config import (
    CINEMATICAS, MISIONES, TITULO, CARPETA_FONDOS, FONDO_COMBATE,
    ZONAS, TRANSICIONES, PARAMETROS, ANIMACIONES, CONTROLES,
)

RAIZ = Path(__file__).resolve().parents[2]

# No se revelan las palabras de la promesa ni el desenlace del último intercambio.

class Luchador7(Fighter):
    """Escala por secuencia, sin agrandar poses de caída ni incluir márgenes."""
    def _cargar_animaciones(self, rutas_por_estado):
        resultado = {}
        altura = self.tamano_sprite[1]
        for estado, rutas in rutas_por_estado.items():
            originales = []
            for ruta in rutas:
                im = pygame.image.load(ruta).convert_alpha()
                mascara = pygame.mask.from_surface(im,159).to_surface(
                    setcolor=(255,255,255,255),unsetcolor=(255,255,255,0))
                im.blit(mascara,(0,0),special_flags=pygame.BLEND_RGBA_MULT)
                caja = im.get_bounding_rect(min_alpha=160)
                if caja.width and caja.height: originales.append(im.subsurface(caja).copy())
            if not originales: continue
            # Recuperación de pie como referencia de ataques; primera pose para caída.
            if estado.startswith('attack'): referencia = originales[-1].get_height()
            elif estado == 'death': referencia = originales[0].get_height()
            else: referencia = sorted(im.get_height() for im in originales)[len(originales)//2]
            factor = altura/max(1,referencia)
            resultado[estado] = [pygame.transform.smoothscale(im,
                (max(1,round(im.get_width()*factor)),max(1,round(im.get_height()*factor))))
                for im in originales]
        base = resultado.get('idle',[])
        if not base: raise FileNotFoundError('Falta reposo de combate de '+self.nombre)
        for estado in self.DURACIONES:
            resultado.setdefault(estado,base[:1])
        return resultado

    def obtener_hitbox_ataque(self):
        caja = super().obtener_hitbox_ataque()
        if caja is not None:
            caja.y = self.rect.top+12
            caja.height = max(30,self.rect.height-20)
            alcance = round(self.rect.height*.65)
            caja.width = alcance
            caja.x = self.rect.right-4 if self.direccion>0 else self.rect.left-alcance+4
        return caja

class Recursos7(Recursos):
    def actor(self, nombre, estado, altura):
        if nombre not in self.referencias:
            ruta = RAIZ/'assets/characters'/nombre/'idle/idle_01.png'
            if not ruta.exists():
                ref = self.imagen(f'assets/characters/{nombre}/combat/idle/idle_01.png')
                if ref is not None:
                    self.referencias[nombre] = max(1,ref.get_bounding_rect(min_alpha=180).height)
        return super().actor(nombre,estado,altura)

    def fondo(self, nombre, mundo=None):
        clave = ('fondo7', nombre, mundo)
        if clave not in self.cache:
            im = self.imagen(CARPETA_FONDOS + '/' + nombre + '.png')
            if im is None:
                raise FileNotFoundError('Falta fondo del capítulo VII: ' + nombre)
            self.cache[clave] = pygame.transform.smoothscale(im, (mundo or self.ancho, self.alto))
        return self.cache[clave]

class Capitulo7Scene(Capitulo6Scene):
    def __init__(self, ancho, alto):
        self.ancho, self.alto = ancho, alto
        self.r = Recursos7(ancho, alto)
        self.interfaz = HUDSystem()
        self.controles = TutorialSystem()
        self.fuente = pygame.font.SysFont('Georgia', 18)
        self.pequena = pygame.font.SysFont('Arial', 16)
        self.titulo = pygame.font.SysFont('Georgia', 20, bold=True)
        self.reiniciar()

    def reiniciar(self):
        self.terminada = self.solicita_salir = self.ayuda = False
        self.tiempo = self.distancia = self.camara = 0.
        self.caminando = False
        self.direccion = 1
        self.dialogo = None
        self.cine('inicio')

    @property
    def suelo(self):
        return round(self.alto * PARAMETROS['suelo'])

    def cine(self, nombre):
        self.estado, self.cine_nombre = 'cine', nombre
        self.indice = 0
        self.cine_t = 0.
        self.ayuda = False
        self.planos = CINEMATICAS[nombre]

    def avanzar_cine(self):
        if self.cine_t < PARAMETROS['pausa_dialogo']:
            return
        self.indice += 1
        self.cine_t = 0.
        if self.indice < len(self.planos):
            return
        tipo, destino = TRANSICIONES[self.cine_nombre]
        self.transicionar(tipo,destino)

    def transicionar(self,tipo,destino):
        if tipo == 'cine': self.cine(destino)
        elif tipo == 'exploracion': self.explorar(destino)
        elif tipo == 'combate': self.combate(destino)
        elif tipo == 'fin': self.terminada = True

    def explorar(self,zona):
        self.estado,self.zona = 'exploracion',zona
        self.ancho_mundo = self.ancho*PARAMETROS['ancho_mundo']
        self.x = ZONAS[zona]['inicio_x']*self.ancho_mundo/PARAMETROS['referencia'][0]
        self.distancia = 0.
        self.direccion = 1
        self.caminando = False
        self.camara = max(0,min(self.ancho_mundo-self.ancho,self.x-self.ancho*.4))

    def punto_interaccion(self):
        zona = ZONAS[self.zona]
        sx = self.ancho_mundo/PARAMETROS['referencia'][0]
        sy = self.alto/PARAMETROS['referencia'][1]
        return zona['punto'][0]*sx,zona['punto'][1]*sy,zona['radio']*sx

    def puede_interactuar(self):
        if self.estado != 'exploracion': return False
        x,_,radio = self.punto_interaccion()
        return abs(self.x-x) <= radio

    def crear_luchador(self, nombre, x, vida):
        estados = ANIMACIONES
        base = RAIZ/'assets/characters'/nombre/'combat'
        rutas = {estado: [str(p) for p in sorted((base/carpeta).glob('*.png'))]
                 for estado, carpeta in estados.items()}
        if nombre == 'arthur_dayne': rutas['attack_heavy'] = [str(p) for p in sorted((base/'thrust').glob('*.png'))]
        if nombre == 'eddard': rutas['attack_heavy'] = rutas['attack_normal']
        altura = round(self.alto*PARAMETROS['altura_actor'])
        f = Luchador7(x, self.suelo, self.ancho, rutas, nombre=nombre,
                    tamano_sprite=(altura,altura), vida=vida, velocidad=PARAMETROS['velocidad_combate'])
        f.rect = pygame.Rect(round(x),self.suelo-altura,round(altura*.32),altura)
        # Oswell fue dibujado mirando a la izquierda; normalizar su orientación base.
        if nombre in ('oswell_whent', 'arthur_dayne'):
            for estado, frames in f.animaciones.items():
                f.animaciones[estado] = [pygame.transform.flip(im,True,False) for im in frames]
        f.direccion = 1 if nombre == 'eddard' else -1
        return f

    def combate(self, rival):
        self.estado, self.rival = 'combate', rival
        self.jugador = self.crear_luchador('eddard', self.ancho*.23, PARAMETROS['vida_ned'])
        self.enemigo = self.crear_luchador(rival, self.ancho*.7, PARAMETROS['vida_arthur'] if rival == 'arthur_dayne' else PARAMETROS['vida_oswell'])
        self.camara = 0.
        self.ai_t = .85
        self.anticipacion = 0.
        self.fuerte = False
        self.turno = 0
        self.derrota_t = 0.
        self.esquiva_t = self.esquiva_cd = 0.

    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN: return
        k = evento.key
        if k == pygame.K_ESCAPE:
            if self.ayuda: self.ayuda = False
            else: self.solicita_salir = True
            return
        if k in (pygame.K_h, pygame.K_F1):
            self.ayuda = not self.ayuda
            return
        if self.ayuda:
            if k in (pygame.K_RETURN,pygame.K_SPACE): self.ayuda = False
            return
        if self.estado == 'cine' and k in (pygame.K_RETURN,pygame.K_SPACE): self.avanzar_cine()
        elif self.estado == 'derrota' and k in (pygame.K_r,pygame.K_RETURN): self.combate(self.rival)
        elif self.estado == 'combate' and self.jugador.esta_vivo:
            if k == pygame.K_j: self.jugador.iniciar_ataque()
            elif k == pygame.K_k: self.jugador.iniciar_ataque(True)
            elif k == pygame.K_SPACE and self.esquiva_cd <= 0 and self.jugador.estado not in self.jugador.ESTADOS_BLOQUEADOS:
                self.esquiva_t = .2
                self.esquiva_cd = .85
                self.jugador.invulnerabilidad = .3
        elif k == pygame.K_e and self.puede_interactuar():
            self.transicionar(*ZONAS[self.zona]['destino'])

    @staticmethod
    def golpear(a, b):
        h = a.obtener_hitbox_ataque()
        if h and h.colliderect(b.rect) and not a.ya_golpeo(b.identificador):
            b.recibir_danio(a.danio_actual, a.rect.centerx)
            a.registrar_golpe(b.identificador)

    def actualizar(self, dt, teclas=None):
        dt = max(0., min(dt,.05))
        if self.ayuda or self.solicita_salir or self.terminada: return
        self.tiempo += dt
        if self.estado == 'cine':
            self.cine_t += dt
            if self.cine_nombre == 'negro' and self.cine_t >= PARAMETROS['negro']: self.avanzar_cine()
            return
        if self.estado == 'derrota': return
        teclas = pygame.key.get_pressed() if teclas is None else teclas
        d = int(bool(teclas[pygame.K_d] or teclas[pygame.K_RIGHT]))-int(bool(teclas[pygame.K_a] or teclas[pygame.K_LEFT]))
        if self.estado == 'exploracion':
            self.caminando = bool(d)
            if d: self.direccion = d
            self.x = max(80,min(self.ancho_mundo-150,self.x+d*PARAMETROS['velocidad_exploracion']*dt))
            self.distancia += abs(d*PARAMETROS['velocidad_exploracion']*dt)
            self.camara = max(0,min(self.ancho_mundo-self.ancho,self.x-self.ancho*.4))
            return
        p,e = self.jugador,self.enemigo
        if not p.esta_vivo:
            p.actualizar(dt)
            self.derrota_t += dt
            if self.derrota_t >= 1.3: self.estado = 'derrota'
            return
        p.establecer_bloqueo(teclas[pygame.K_l])
        self.esquiva_cd = max(0,self.esquiva_cd-dt)
        if self.esquiva_t > 0:
            self.esquiva_t -= dt
            p.rect.x = max(0,min(self.ancho-p.rect.width,p.rect.x+p.direccion*600*dt))
        else: p.mover(d,dt)
        distancia = p.rect.centerx-e.rect.centerx
        e.direccion = 1 if distancia>0 else -1
        fase2 = self.rival == 'arthur_dayne' and e.vida <= e.vida_maxima/2
        if self.anticipacion > 0:
            self.anticipacion -= dt
            if self.anticipacion <= 0:
                e.establecer_bloqueo(False)
                e.iniciar_ataque(self.fuerte)
                self.ai_t = .55 if fase2 else 1.05
        elif e.estado not in e.ESTADOS_BLOQUEADOS:
            self.ai_t -= dt
            e.establecer_bloqueo(self.ai_t>.6 and self.rival=='arthur_dayne')
            if abs(distancia)>self.jugador.rect.width+self.jugador.rect.height*.48: e.mover(e.direccion,dt)
            else:
                e.mover(0,dt)
                if self.ai_t <= 0:
                    self.turno += 1
                    self.fuerte = self.turno%3==0
                    self.anticipacion = .7 if self.fuerte else (.23 if fase2 else .38)
        p.actualizar(dt); e.actualizar(dt)
        self.golpear(p,e)
        if e.esta_vivo: self.golpear(e,p)
        if not e.esta_vivo:
            self.cine('arthur' if self.rival=='oswell_whent' else 'negro')

    def actor_exploracion(self,pantalla,nombre,x,altura=175,pose='idle',direccion=1):
        frames=self.r.actor(nombre,pose,altura)
        if not frames:return
        indice = int(self.distancia/24) if pose=='walk' else int(self.tiempo/.18) if pose.startswith('combat/') else 0
        im,cx,base=frames[indice%len(frames)]
        if direccion<0: im=pygame.transform.flip(im,True,False);cx=im.get_width()-cx
        pantalla.blit(im,(round(x-self.camara-cx),self.suelo-base))

    texto_lineas = Capitulo5Scene.texto_lineas

    def hablar(self,pantalla,quien,texto):
        Capitulo5Scene.panel(self,pantalla,quien,texto)

    def objetivo_panel(self,pantalla,texto):
        # Mismo HUD de Harrenhal y de los recorridos del capítulo III.
        misiones = MISIONES
        if self.estado == 'exploracion':
            paso = ZONAS[self.zona]['paso']
        else:
            paso = 1 if self.rival == 'oswell_whent' else 2
        capa = pygame.Surface((self.ancho,self.alto),pygame.SRCALPHA)
        self.interfaz.dibujar_lista(capa,TITULO,misiones,paso)
        # En combate, la vida ocupa la cabecera como en el capítulo III.
        pantalla.blit(capa,(0,74 if self.estado in ('combate','derrota') else 0))
        ayuda = self.interfaz.fuente_ayuda.render('H / F1 · Controles',True,self.interfaz.gris)
        pantalla.blit(ayuda,(self.ancho-ayuda.get_width()-16,self.alto-24))

    def dibujar_controles(self,pantalla):
        contexto = 'combate' if self.estado == 'derrota' else self.estado
        self.controles.mostrar(*CONTROLES[contexto])
        self.controles.dibujar(pantalla)

    def dibujar(self,pantalla):
        pantalla.fill((0,0,0))
        if self.estado=='cine':
            fondo,quien,texto=self.planos[self.indice]
            if fondo: pantalla.blit(self.r.fondo(fondo),(0,0))
            if texto:self.hablar(pantalla,quien,texto)
        else:
            if self.estado=='exploracion':
                fondo=ZONAS[self.zona]['fondo']
                pantalla.blit(self.r.fondo(fondo,self.ancho_mundo),(-round(self.camara),0))
                # Los acompañantes aparecen exclusivamente en las cinemáticas.
                self.actor_exploracion(pantalla,'eddard',self.x,round(self.alto*PARAMETROS['altura_actor']),
                    'walk' if self.caminando else 'idle',self.direccion)
                objetivo=ZONAS[self.zona]['objetivo']
                px,py,_ = self.punto_interaccion()
                pantalla_x = px-self.camara
                if 12 <= pantalla_x <= self.ancho-12:
                    self.interfaz.dibujar_marcador(pantalla,pantalla_x,
                        ZONAS[self.zona]['marcador_y']*self.alto/PARAMETROS['referencia'][1])
                if self.puede_interactuar():
                    self.interfaz.dibujar_interaccion(pantalla,pantalla_x,self.alto-65,
                        ZONAS[self.zona]['accion'])
            else:
                pantalla.blit(self.r.fondo(FONDO_COMBATE),(0,0))
                self.enemigo.dibujar(pantalla);self.jugador.dibujar(pantalla)
                ancho_barra=min(220,round(self.ancho*.27))
                for f,x in [(self.jugador,18),(self.enemigo,self.ancho-ancho_barra-18)]:
                    nombre='Ned' if f is self.jugador else ('Arthur Dayne' if self.rival=='arthur_dayne' else 'Oswell Whent')
                    base=self.interfaz.crear_panel(ancho_barra,60)
                    base.blit(self.interfaz.fuente_titulo.render(nombre.upper(),True,self.interfaz.dorado),(12,8))
                    pygame.draw.rect(base,(55,37,35),(12,31,ancho_barra-24,8))
                    pygame.draw.rect(base,(170,55,48),(12,31,round((ancho_barra-24)*f.vida/f.vida_maxima),8))
                    base.blit(self.interfaz.fuente_ayuda.render(f'Vida: {f.vida}/{f.vida_maxima}',True,self.interfaz.blanco),(12,44))
                    pantalla.blit(base,(x,16))
                objetivo='Resiste y encuentra una abertura' if self.rival=='arthur_dayne' else 'Abre paso hacia la entrada'
                if self.anticipacion>0:
                    aviso=self.pequena.render('¡Golpe fuerte!' if self.fuerte else 'Ataque',True,ORO)
                    pantalla.blit(aviso,aviso.get_rect(center=(self.enemigo.rect.centerx,self.enemigo.rect.top-20)))
            self.objetivo_panel(pantalla,objetivo)
            if self.estado=='derrota':
                Capitulo5Scene.panel(self,pantalla,'NED HA CAÍDO',
                    'Repite únicamente el duelo actual.', 'ENTER / R: reintentar · ESC: menú')
        if self.ayuda:
            self.dibujar_controles(pantalla)
