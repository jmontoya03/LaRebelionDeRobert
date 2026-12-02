"""Capítulo IV: campaña del Tridente, cinemáticas y combate con checkpoints."""
from pathlib import Path
import pygame
from src.data.capitulo4_config import DIALOGOS
from src.entities.robert import Robert
from src.entities.enemy import Enemy
from src.scenes.batalla_campanas import EddardAliado, GuardiaCampanas

BASE = Path('assets/backgrounds/capitulo_04')
ORO = (220, 185, 120)
BLANCO = (240, 235, 225)


class Rhaegar:
    """IA de tres fases con anticipación, combo y recuperación vulnerable."""
    def __init__(self, suelo, ancho):
        self.rect = pygame.Rect(720, suelo-145, 68, 145)
        self.suelo, self.ancho = suelo, ancho
        self.vida_maxima = self.vida = 240
        self.identificador = 'rhaegar'
        self.muerto = False
        self.estado, self.reloj, self.direccion = 'idle', 0., -1
        self.espera, self.invulnerable, self.combo = .8, 0., False
        self.frames = {}
        base = Path('assets/characters/rhaegar/combat')
        for estado in ('idle','walk','block','prepare','attack','prepare_thrust','thrust','recover','hurt','defeat'):
            self.frames[estado] = []
            for p in sorted((base/estado).glob('*.png')):
                im = pygame.image.load(str(p)).convert_alpha()
                # Calibración corporal por altura de cabeza en las poses extendidas.
                b = im.get_bounding_rect(min_alpha=32)
                altura = {'attack_01': 117, 'thrust_01': 100}.get(p.stem, 170)
                escala = altura/max(1,b.height)
                figura = pygame.transform.smoothscale(im.subsurface(b),
                    (max(1,round(b.width*escala)),max(1,round(b.height*escala))))
                self.frames[estado].append(figura)
        self.distancia = 0.

    def cambiar(self, estado):
        self.estado, self.reloj = estado, 0.

    def recibir_danio(self, cantidad, atacante_x=None, fuerte=False):
        if self.muerto or self.invulnerable>0:
            return
        frontal = atacante_x is None or (atacante_x-self.rect.centerx)*self.direccion>=0
        if self.estado=='block' and frontal:
            if not fuerte:
                cantidad = max(1, int(cantidad*.18))
            else:
                self.cambiar('recover')
        self.vida = max(0,self.vida-int(cantidad))
        self.invulnerable = .22
        if self.vida==0:
            self.muerto=True; self.cambiar('defeat')
        elif self.estado not in ('thrust','attack','recover'):
            self.cambiar('hurt')

    def actualizar(self, dt, objetivo):
        self.reloj += dt
        self.invulnerable=max(0,self.invulnerable-dt)
        self.espera=max(0,self.espera-dt)
        if self.muerto: return 0
        fase=1 if self.vida>160 else 2 if self.vida>80 else 3
        distancia=objetivo.centerx-self.rect.centerx
        if self.estado in ('idle','walk','block'):
            self.direccion=1 if distancia>=0 else -1
            if self.estado=='block' and self.reloj<.65: return 0
            if abs(distancia)>125:
                self.estado='walk'
                paso=round(self.direccion*155*dt)
                self.rect.x=max(0,min(self.ancho-self.rect.width,self.rect.x+paso))
                self.distancia+=abs(paso)
            elif self.espera<=0:
                self.combo = fase>=2
                # Elección determinista alterna defensa y ataques, sin azar por frame.
                self.turno=getattr(self,'turno',0)+1
                self.cambiar('prepare_thrust' if fase==3 and self.turno%3==0 else
                             'block' if self.turno%4==0 else 'prepare')
            else: self.estado='idle'
        elif self.estado in ('prepare','prepare_thrust'):
            if self.reloj >= (.85 if self.estado=='prepare_thrust' else .55):
                self.segundo=False; self.golpeado=False
                self.cambiar('thrust' if self.estado=='prepare_thrust' else 'attack')
        elif self.estado in ('attack','thrust'):
            estocada=self.estado=='thrust'
            if estocada and self.reloj<.22:
                self.rect.x=max(0,min(self.ancho-self.rect.width,self.rect.x+round(self.direccion*330*dt)))
            alcance=205 if estocada else 145
            caja=pygame.Rect(self.rect.centerx if self.direccion>0 else self.rect.centerx-alcance,
                             self.rect.y+20,alcance,100)
            danio=0
            if .12<=self.reloj<=.30 and not self.golpeado and caja.colliderect(objetivo):
                self.golpeado=True; danio=23 if estocada else 13
            if self.reloj>.43:
                if not estocada and self.combo and not self.segundo:
                    self.segundo=True; self.golpeado=False; self.reloj=0
                else: self.cambiar('recover'); self.espera=.6
            return danio
        elif self.estado=='recover' and self.reloj>1.05:
            self.cambiar('idle')
        elif self.estado=='hurt' and self.reloj>.3:
            self.cambiar('recover')
        return 0

    def dibujar(self, pantalla, camara):
        frames=self.frames.get(self.estado) or self.frames['idle']
        if not frames:return
        i=int(self.distancia/22)%len(frames) if self.estado=='walk' else int(self.segundo) if self.estado=='attack' else 0
        im=frames[min(i,len(frames)-1)]
        if self.direccion<0:im=pygame.transform.flip(im,True,False)
        pantalla.blit(im,im.get_rect(midbottom=(self.rect.centerx-camara,self.suelo)))


class Capitulo4Scene:
    def __init__(self, ancho, alto):
        self.ancho,self.alto=ancho,alto
        self.fuente=pygame.font.SysFont('Georgia',18)
        self.pequena=pygame.font.SysFont('Arial',14)
        self.titulo=pygame.font.SysFont('Georgia',23,bold=True)
        self.imagenes={}
        for p in BASE.glob('*.png'):
            im=pygame.image.load(str(p)).convert()
            self.imagenes[p.stem]=pygame.transform.smoothscale(im,(1920,alto) if p.stem in ('camino_tridente','vado_tridente','duelo_tridente') else (ancho,alto))
        self.reiniciar()

    def reiniciar(self):
        self.terminada=self.solicita_salir=False
        self.ayuda=False; self.tiempo=0.
        self.cinematica(1)

    def cinematica(self, numero):
        self.estado='cine'; self.numero=numero; self.indice=0
        self.lineas=list(DIALOGOS[numero])
        if numero==1:self.lineas.append(('Narrador','Un cuerno anuncia el avance del ejército rebelde.'))
        if numero==6:
            self.lineas=[('','Robert levanta el martillo para el último golpe.'),
                         ('','El martillo rompe la coraza. Los rubíes caen al Tridente.'),
                         ('','Durante un instante, solo se escucha el agua.'),*self.lineas]
        if numero==7:self.lineas.append(('','Los soldados trasladan a Barristan para que reciba ayuda.'))
        if numero==8:self.lineas.append(('','Eddard reúne a los hombres que marcharán hacia la capital.'))

    def iniciar_jugable(self, tramo):
        self.estado='juego'; self.tramo=tramo; self.ayuda=False
        self.suelo=self.alto-65; self.mundo=1920 if tramo!='duelo' else self.ancho
        self.robert=Robert(100,self.suelo,self.mundo)
        for k,frames in self.robert.animaciones.items():
            self.robert.animaciones[k]=[pygame.transform.smoothscale(im,(135,180)) for im in frames]
        self.eddard=EddardAliado(self.suelo,self.mundo) if tramo!='duelo' else None
        self.camara=0; self.oleada=0; self.enemigos=[]; self.pendientes=[]; self.aparicion=0
        self.aviso='H / F1: consultar controles'; self.aviso_t=4.
        self.conversacion=None; self.conv_indice=0; self.final_conv=None
        self.informado=False
        if tramo=='duelo':self.enemigos=[Rhaegar(self.suelo,self.mundo)]
        else:self.crear_oleada()

    def crear_oleada(self):
        self.oleada+=1
        n=3 if self.tramo=='camino' else (3,4,4)[self.oleada-1]
        self.pendientes=list(range(n)); self.aparicion=0

    def hablar(self, lineas, despues=None):
        self.robert.establecer_bloqueo(False)
        self.conversacion=lineas; self.conv_indice=0; self.final_conv=despues

    def manejar_evento(self,e):
        if e.type!=pygame.KEYDOWN:return
        if e.key==pygame.K_ESCAPE:self.solicita_salir=True;return
        if self.estado=='cine':
            if e.key in (pygame.K_RETURN,pygame.K_SPACE):
                self.indice+=1
                if self.indice>=len(self.lineas):
                    if self.numero==1:self.iniciar_jugable('camino')
                    elif self.numero==4:self.iniciar_jugable('duelo')
                    elif self.numero==6:self.cinematica(7)
                    elif self.numero==7:self.cinematica(8)
                    else:self.terminada=True
            return
        if self.estado=='derrota':
            if e.key==pygame.K_RETURN:self.iniciar_jugable(self.tramo)
            return
        if self.conversacion:
            if e.key in (pygame.K_RETURN,pygame.K_SPACE):
                self.conv_indice+=1
                if self.conv_indice>=len(self.conversacion):
                    accion=self.final_conv;self.conversacion=None
                    if accion=='vado':self.iniciar_jugable('vado')
                    elif accion=='oleada':self.crear_oleada()
                    elif accion=='encuentro':self.cinematica(4)
            return
        if e.key in (pygame.K_h,pygame.K_F1):self.ayuda=not self.ayuda;return
        if self.ayuda:
            if e.key in (pygame.K_RETURN,pygame.K_SPACE):self.ayuda=False
            return
        if e.key==pygame.K_SPACE:self.robert.saltar()
        elif e.key==pygame.K_j:self.robert.iniciar_ataque(False)
        elif e.key==pygame.K_k:self.robert.iniciar_ataque(True)
        elif e.key==pygame.K_e and self.tramo=='camino' and not self.informado:
            self.informado=True;self.hablar(DIALOGOS[2][:1])

    def actualizar(self,dt):
        dt=min(.05,max(0,float(dt))); self.tiempo+=dt
        if self.estado!='juego' or self.ayuda or self.conversacion or self.solicita_salir:return
        self.aviso_t=max(0,self.aviso_t-dt)
        teclas=pygame.key.get_pressed()
        direccion=int(teclas[pygame.K_d] or teclas[pygame.K_RIGHT])-int(teclas[pygame.K_a] or teclas[pygame.K_LEFT])
        self.robert.establecer_bloqueo(teclas[pygame.K_l]);self.robert.mover(direccion,dt);self.robert.actualizar(dt)
        if self.tramo=='camino' and not self.informado and self.robert.rect.centerx>260:
            self.informado=True;self.hablar(DIALOGOS[2][:1]);return
        self.aparicion-=dt
        if self.pendientes and self.aparicion<=0:
            i=self.pendientes.pop(0); pesado=self.tramo=='vado' and self.oleada==2 and i==3
            guardia=self.tramo=='vado' and self.oleada>=2 and i%2==0
            e=GuardiaCampanas(x=min(self.mundo-100,self.robert.rect.centerx+420+i*50),suelo_y=self.suelo,
                nombre='Infante pesado' if pesado else 'Guardia realista' if guardia else 'Soldado realista',
                sprite_key='capitan_realista' if pesado else 'soldado_realista',vida=95 if pesado else 48,
                danio=17 if pesado else 9,velocidad=70 if pesado else 100,defensivo=guardia)
            for k,frames in e.animaciones.items():
                e.animaciones[k]=[pygame.transform.smoothscale(im,(135,180)) for im in frames]
            self.enemigos.append(e);self.aparicion=1.25
        for e in self.enemigos:
            danio=e.actualizar(dt,self.robert.rect)
            if danio:self.robert.recibir_danio(danio,e.rect.centerx)
        hit=self.robert.obtener_hitbox_ataque()
        for e in self.enemigos:
            if hit and not e.muerto and hit.colliderect(e.rect) and not self.robert.ya_golpeo(e.identificador):
                fuerte=self.robert.estado=='attack_heavy'
                if isinstance(e,Rhaegar):e.recibir_danio(self.robert.danio_actual,self.robert.rect.centerx,fuerte)
                else:e.recibir_impacto(self.robert.danio_actual,self.robert.rect.centerx,fuerte)
                self.robert.registrar_golpe(e.identificador)
        if self.eddard:self.eddard.actualizar(dt,self.robert,self.enemigos)
        # Separación horizontal suave; nunca desplaza a Robert.
        vivos=sorted([e for e in self.enemigos if not e.muerto],key=lambda e:e.rect.x)
        for a,b in zip(vivos,vivos[1:]):
            if b.rect.left<a.rect.right+8:b.rect.left=min(self.mundo-b.rect.width,a.rect.right+8)
        self.camara=max(0,min(self.mundo-self.ancho,int(self.robert.rect.centerx-self.ancho*.42)))
        if self.robert.vida<=0:self.estado='derrota';return
        if self.pendientes or any(not e.muerto for e in self.enemigos):return
        if self.tramo=='duelo':self.cinematica(6)
        elif self.tramo=='camino':
            if self.robert.rect.centerx>self.mundo-180:self.hablar(DIALOGOS[2][1:],'vado')
        elif self.oleada<3:
            lineas=[('Eddard','¡Adelante! ¡Que los nuestros ocupen la ribera!')] if self.oleada==1 else [
                ('Soldado rebelde','¡El paso está abierto!'),('Robert','¡Que crucen los hombres!'),('Eddard','¡Vuelven a formar! ¡No abandonéis la posición!')]
            self.hablar(lineas,'oleada')
        else:self.hablar([('Soldado rebelde','¡Llegan los hombres de lord Arryn!'),('Hoster','¡Asegurad las orillas! ¡Mantened libre el cruce!'),('Jon Arryn','¡Que avance la segunda línea! ¡Sostened a los hombres del frente!')],'encuentro')

    def fondo_cine(self):
        n=self.numero;i=self.indice
        if n==1:return 'consejo_tridente_'+('04' if i==len(self.lineas)-1 else '01' if i==0 else '02' if i<3 else '03')
        if n==4:return 'encuentro_rhaegar_01' if i<2 else 'encuentro_rhaegar_02'
        if n==6:return ['golpe_final_preparacion','rubies_tridente_01','rubies_tridente_02','rubies_tridente_03'][min(i,3)]
        if n==7:return 'barristan_03' if i==len(self.lineas)-1 else 'barristan_01' if i<5 else 'barristan_02'
        return 'cierre_tridente_03' if i==len(self.lineas)-1 else 'cierre_tridente_01' if i<5 else 'cierre_tridente_02'

    def panel(self,pantalla,nombre,texto):
        lineas=[];actual=''
        for palabra in texto.split():
            prueba=(actual+' '+palabra).strip()
            if actual and self.fuente.size(prueba)[0]>self.ancho-90:lineas.append(actual);actual=palabra
            else:actual=prueba
        if actual:lineas.append(actual)
        h=max(110,65+len(lineas)*24)
        p=pygame.Surface((self.ancho-40,h),pygame.SRCALPHA);p.fill((12,14,19,235))
        pygame.draw.rect(p,ORO,p.get_rect(),2,border_radius=6)
        p.blit(self.fuente.render(nombre,True,ORO),(16,10))
        for i,l in enumerate(lineas):p.blit(self.fuente.render(l,True,BLANCO),(16,37+24*i))
        p.blit(self.pequena.render('ENTER / ESPACIO: continuar',True,(180,180,180)),(16,h-22))
        pantalla.blit(p,(20,self.alto-h-12))

    def dibujar(self,pantalla):
        pantalla.fill((25,29,35))
        if self.estado=='cine':
            im=self.imagenes.get(self.fondo_cine())
            if im:pantalla.blit(im,(0,0))
            self.panel(pantalla,*self.lineas[self.indice]);return
        clave={'camino':'camino_tridente','vado':'vado_tridente','duelo':'duelo_tridente'}[self.tramo]
        im=self.imagenes.get(clave)
        if im:pantalla.blit(im,(-self.camara,0))
        if self.eddard:self.eddard.dibujar(pantalla,self.camara)
        for e in self.enemigos:e.dibujar(pantalla,self.camara)
        self.robert.dibujar(pantalla,self.camara)
        objetivo=('Derrota a la avanzadilla y alcanza el vado' if self.tramo=='camino' else
                  f'Asegura el vado · Etapa {self.oleada}/3' if self.tramo=='vado' else 'Derrota a Rhaegar Targaryen')
        p=pygame.Surface((440,96),pygame.SRCALPHA);p.fill((12,14,19,215));pygame.draw.rect(p,ORO,p.get_rect(),1)
        p.blit(self.fuente.render('LA BATALLA DEL TRIDENTE',True,ORO),(12,8))
        p.blit(self.pequena.render(objetivo,True,BLANCO),(12,38))
        p.blit(self.pequena.render(f'Vida: {self.robert.vida}/100   ·   H / F1: controles',True,BLANCO),(12,68))
        pantalla.blit(p,(18,16))
        if self.tramo=='duelo':
            jefe=self.enemigos[0];x=self.ancho-320
            pantalla.blit(self.fuente.render('RHAEGAR TARGARYEN',True,ORO),(x,20))
            pygame.draw.rect(pantalla,(65,30,30),(x,50,300,12))
            pygame.draw.rect(pantalla,(180,55,48),(x,50,round(300*jefe.vida/jefe.vida_maxima),12))
        if self.conversacion:self.panel(pantalla,*self.conversacion[self.conv_indice])
        elif self.estado=='derrota':self.panel(pantalla,'ROBERT HA CAÍDO','ENTER: reintentar esta sección · ESC: menú')
        elif self.ayuda:self.panel(pantalla,'CONTROLES','A/D o flechas: moverse · ESPACIO: saltar · J: ataque · K: golpe fuerte · L: bloquear. ENTER: cerrar ayuda.')
        elif self.aviso_t>0:pantalla.blit(self.pequena.render(self.aviso,True,ORO),(24,self.alto-26))
