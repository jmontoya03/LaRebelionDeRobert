"""Capítulo VI: resistencia, relevos, provisiones y navegación sigilosa."""
from pathlib import Path
import math
import pygame
from src.data.capitulo6_config import DIALOGOS, TAREAS

RAIZ = Path(__file__).resolve().parents[2]
ORO = (220, 185, 120)
BLANCO = (238, 234, 224)
FONDOS_JUGABLES = {'patio_bastion', 'almacen_bastion', 'murallas_bastion', 'mar_bloqueo'}


class Recursos:
    """Carga diferida; conserva una escala común por personaje y sus anclajes."""
    def __init__(self, ancho, alto):
        self.ancho, self.alto = ancho, alto
        self.cache = {}
        self.faltantes = set()
        self.referencias = {}

    def imagen(self, ruta):
        if ruta not in self.cache:
            archivo = RAIZ / ruta
            try:
                self.cache[ruta] = pygame.image.load(str(archivo)).convert_alpha()
            except (OSError, pygame.error):
                self.faltantes.add(ruta)
                self.cache[ruta] = None
        return self.cache[ruta]

    def fondo(self, nombre, mundo=None):
        ancho = mundo or (self.ancho * 2 if nombre in FONDOS_JUGABLES else self.ancho)
        clave = ('fondo', nombre, ancho)
        if clave not in self.cache:
            im = self.imagen('assets/backgrounds/capitulo_06/' + nombre + '.png')
            if im is None:
                im = pygame.Surface((ancho, self.alto)); im.fill((31, 37, 44))
            else:
                im = pygame.transform.smoothscale(im, (ancho, self.alto))
            self.cache[clave] = im
        return self.cache[clave]

    def actor(self, nombre, estado, altura):
        clave = ('actor', nombre, estado, altura)
        if clave in self.cache:
            return self.cache[clave]
        base = RAIZ / 'assets/characters' / nombre
        rutas = sorted((base / estado).glob('*.png'))
        if not rutas and estado != 'idle':
            self.faltantes.add(f'assets/characters/{nombre}/{estado}/*.png')
            return self.actor(nombre, 'idle', altura)
        if nombre not in self.referencias:
            ref = self.imagen(f'assets/characters/{nombre}/idle/idle_01.png')
            # Referencia corporal de reposo, sin inflar poses sentadas ni las lanzas.
            if ref is not None:
                self.referencias[nombre] = max(1, ref.get_bounding_rect(min_alpha=180).height)
            else:
                self.referencias[nombre] = 1500
        referencia = self.referencias[nombre]
        if estado == 'walk':
            # Algunos archivos llegaron con márgenes distintos a los de reposo.
            # Mediana por secuencia: conserva el tamaño corporal, no el del lienzo.
            alturas = []
            for ruta in rutas:
                original = self.imagen(str(ruta.relative_to(RAIZ)))
                if original is not None:
                    alturas.append(original.get_bounding_rect(min_alpha=180).height)
            if alturas:
                referencia = max(1, sorted(alturas)[len(alturas)//2])
        factor = altura / referencia
        frames = []
        for ruta in rutas:
            im = self.imagen(str(ruta.relative_to(RAIZ)))
            if im is not None:
                # Ignorar el resplandor tenue añadido por algunas generaciones.
                # El lienzo mantiene la misma escala y centro en toda la secuencia.
                im = im.copy()
                mascara = pygame.mask.from_surface(im, 159).to_surface(
                    setcolor=(255,255,255,255), unsetcolor=(255,255,255,0))
                im.blit(mascara, (0,0), special_flags=pygame.BLEND_RGBA_MULT)
                size = (max(1, round(im.get_width()*factor)),
                        max(1, round(im.get_height()*factor)))
                scaled = pygame.transform.smoothscale(im, size)
                caja = im.get_bounding_rect(min_alpha=180)
                banda = pygame.Rect(0, caja.top, im.get_width(), max(1, round(caja.height*.25)))
                partes = pygame.mask.from_surface(im.subsurface(banda),159).get_bounding_rects()
                cabeza = max(partes,key=lambda r:r.width*r.height) if partes else caja
                ancla = cabeza.centerx
                frames.append((scaled, round(ancla*factor), round(caja.bottom*factor)))
        if not frames:
            self.faltantes.add(f'assets/characters/{nombre}/{estado}/*.png')
        self.cache[clave] = frames
        return frames

    def objeto(self, nombre, ancho, alto=None):
        clave = ('objeto', nombre, ancho, alto)
        if clave not in self.cache:
            im = self.imagen(f'assets/objects/capitulo_06/{nombre}.png')
            if im is None:
                self.cache[clave] = None
            else:
                # Los dos botes comparten exactamente el mismo lienzo y escala.
                if nombre.startswith('bote_'):
                    h = alto or round(ancho * im.get_height()/im.get_width())
                    self.cache[clave] = pygame.transform.smoothscale(im, (ancho, h))
                else:
                    rect = im.get_bounding_rect(min_alpha=180)
                    if not rect.width or not rect.height:
                        self.cache[clave] = None
                    else:
                        h = alto or max(1, round(ancho*rect.height/rect.width))
                        self.cache[clave] = pygame.transform.smoothscale(im.subsurface(rect), (ancho, h))
        return self.cache[clave]


class Capitulo6Scene:
    def __init__(self, ancho, alto):
        self.ancho, self.alto = ancho, alto
        self.r = Recursos(ancho, alto)
        self.fuente = pygame.font.SysFont('Georgia', 18)
        self.pequena = pygame.font.SysFont('Arial', 16)
        self.titulo = pygame.font.SysFont('Georgia', 20, bold=True)
        self.reiniciar()

    def reiniciar(self):
        self.terminada = self.solicita_salir = False
        self.ayuda = False
        self.ayudas_vistas = set()
        self.tiempo = self.distancia = 0.
        self.dialogo = None
        self.etapa = 0
        self.zona = 'patio'
        self.x, self.camara, self.direccion = 180., 0., 1
        self.caminando = False
        self.relevos = []
        self.aviso = ''
        self.aviso_t = 0.
        self.repartos = set()
        self.cine('apertura')

    def cine(self, nombre):
        self.estado, self.cine_nombre = 'cine', nombre
        self.dialogo = None
        self.ayuda = False
        self.indice = 0
        self.cine_t = 0.
        d = DIALOGOS
        def lineas(fondo, clave):
            return [(fondo, a, b) for a, b in d[clave]]
        if nombre == 'apertura':
            self.planos = [('asedio_bastion_01', 'Narrador', 'Bastión de Tormentas resiste. Los Tyrell cierran los caminos y los Redwyne vigilan el mar.'),
                           *[(('asedio_bastion_02' if i < 4 else 'asedio_bastion_04'), a, b)
                             for i, (a, b) in enumerate(d['apertura'][:4])],
                           ('asedio_bastion_03', '', 'Dentro del castillo, las raciones vuelven a reducirse.'),
                           *[('asedio_bastion_04', a, b) for a, b in d['apertura'][4:]]]
        elif nombre == 'davos':
            self.planos = [('bloqueo_davos_01', '', 'Una noche posterior. Cebollas y pescado salado viajan entre las cuerdas de una pequeña embarcación.'),
                           *lineas('bloqueo_davos_02', 'davos'),
                           ('bloqueo_davos_03', 'Davos', 'Entre las patrullas y la costa todavía queda un paso.')]
        elif nombre == 'llegada':
            self.planos = [('llegada_davos_01', *d['llegada'][0]),
                           *[('llegada_davos_02', a, b) for a, b in d['llegada'][1:]]]
            # El reparto pertenece a la sección jugable siguiente, tras el recuento.
        elif nombre == 'rendicion':
            self.planos = []
            for i, (a, b) in enumerate(d['rendicion']):
                fondo = ('rendicion_tyrell_01' if i < 3 else
                         'rendicion_tyrell_02' if i < 6 else 'rendicion_tyrell_03')
                self.planos.append((fondo, a, b))
            self.planos.append(('rendicion_tyrell_04', '', 'El campamento se desmonta. Los Redwyne retiran el bloqueo y se abren los caminos.'))
        elif nombre == 'reparto':
            self.planos = [('llegada_davos_03', '', 'Las raciones llegan a los defensores. La comida permite resistir un día más.')]
        else:
            self.planos = [*lineas('cierre_bastion_01', 'ned'),
                           *lineas('cierre_bastion_02', 'recompensa'),
                           ('cierre_bastion_02', 'Narrador', 'Davos recibe tierras y el título de caballero. El castigo por sus años de contrabando se cumple fuera de plano.'),
                           *lineas('cierre_bastion_01', 'partida'),
                           ('cierre_bastion_03', '', 'Ned parte hacia el sur. En Bastión de Tormentas, el asedio ha terminado.')]
        self.r.fondo(self.planos[0][0])

    def fundir(self, destino):
        self.estado, self.destino, self.fundido_t = 'fundido', destino, 0.
        self.ayuda = False

    def fin_cine(self):
        destinos = {'apertura': 'exploracion', 'davos': 'navegacion',
                    'llegada': 'provisiones', 'reparto': 'defensa',
                    'rendicion': 'cierre', 'cierre': 'fin'}
        self.fundir(destinos[self.cine_nombre])

    def entrar_juego(self, etapa, zona, x):
        self.estado, self.etapa, self.zona = 'juego', etapa, zona
        self.x, self.direccion = float(x), 1
        self.camara = max(0., min(self.x-self.ancho/2, self.ancho))
        self.caminando = False
        self.dialogo = None
        if 'tierra' not in self.ayudas_vistas:
            self.ayudas_vistas.add('tierra'); self.ayuda = True

    def iniciar_navegacion(self):
        self.estado = 'navegacion'
        self.barco_x, self.nav_t = 130., 0.
        self.vela = False
        self.alerta = 0.
        self.motivo_fallo = ''
        self.camara = 0.
        self.nav_avisos = set()
        if 'mar' not in self.ayudas_vistas:
            self.ayudas_vistas.add('mar'); self.ayuda = True

    @property
    def suelo(self):
        return self.alto - (90 if self.zona == 'almacen' else 40)

    def notificar(self, texto, duracion=4.):
        self.aviso, self.aviso_t = texto, duracion

    def rutas(self):
        """Puertas explícitas, sólo cuando el objetivo requiere cambiar de área."""
        objetivo = TAREAS[self.etapa][0]
        if objetivo == self.zona:
            return []
        if self.zona == 'patio' and objetivo == 'almacen':
            return [(340, 'Entrar en el almacén', 'almacen', 220)]
        if self.zona == 'almacen':
            return [(160, 'Volver al patio', 'patio', 440)]
        return []

    def punto_actual(self):
        if self.estado != 'juego':
            return None
        rutas = self.rutas()
        if rutas:
            return rutas[0][0], rutas[0][1]
        area, x, accion, _, _ = TAREAS[self.etapa]
        return (x, accion) if area == self.zona else None

    def interactuar(self):
        punto = self.punto_actual()
        if not punto or abs(self.x - punto[0]) > 90:
            return
        if self.rutas():
            _, _, self.zona, self.x = self.rutas()[0]
            self.camara = max(0., min(self.x-self.ancho/2, self.ancho))
            return
        clave = TAREAS[self.etapa][4]
        if clave:
            interlocutor = {9: 665, 10: 1260}.get(self.etapa, punto[0])
            lado = -1 if self.x <= interlocutor else 1
            self.x = max(55., min(1865., interlocutor + lado*112))
            self.direccion = -lado
            self.caminando = False
            self.camara = max(0., min(self.x-self.ancho/2, self.ancho))
            self.dialogo = {'lineas': DIALOGOS[clave], 'indice': 0}
        else:
            self.completar_tarea()

    def completar_tarea(self):
        anterior = self.etapa
        self.dialogo = None
        if anterior == 4:
            self.zona, self.x = 'murallas', 160.
        elif anterior == 5:
            self.relevos.extend([{'x': 540., 'destino': 145., 'pose': 'idle'},
                                 {'x': 650., 'destino': 235., 'pose': 'idle'}])
            self.notificar('Vigilancia reforzada en el acceso terrestre.')
        elif anterior == 6:
            self.relevos.extend([{'x': 1000., 'destino': 760., 'pose': 'sit'},
                                 {'x': 1250., 'destino': 1000., 'pose': 'idle'}])
            self.notificar('El defensor agotado ha sido relevado.')
        elif anterior == 7:
            self.fundir('davos'); return
        elif anterior in (9, 10):
            self.repartos.add(anterior)
            self.notificar('Puesto de reparto activo.')
            if anterior == 10:
                self.etapa = 11
                self.fundir('reparto'); return
        elif anterior == 11:
            self.zona, self.x = 'murallas', 780.
        elif anterior == 12:
            self.relevos.append({'x': 1560., 'destino': 1440., 'pose': 'idle'})
            self.notificar('Relevos confirmados. El cerco sigue en pie.')
        elif anterior == 13:
            self.fundir('rendicion'); return
        self.etapa += 1

    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return
        tecla = evento.key
        if tecla == pygame.K_ESCAPE:
            if self.ayuda:
                self.ayuda = False
            else:
                self.solicita_salir = True
            return
        if tecla in (pygame.K_h, pygame.K_F1) and self.estado in ('juego', 'navegacion', 'fallo'):
            self.ayuda = not self.ayuda; return
        if self.ayuda:
            if tecla in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_e):
                self.ayuda = False
            return
        if self.estado == 'cine' and tecla in (pygame.K_RETURN, pygame.K_SPACE):
            # No se omiten escenas completas por una pulsación ni por repetición.
            if self.cine_t < .22:
                return
            self.indice += 1
            self.cine_t = 0.
            if self.indice >= len(self.planos):
                self.indice = len(self.planos)-1
                self.fin_cine()
        elif self.estado == 'juego':
            if self.dialogo:
                if tecla in (pygame.K_RETURN, pygame.K_SPACE):
                    self.dialogo['indice'] += 1
                    if self.dialogo['indice'] >= len(self.dialogo['lineas']):
                        self.completar_tarea()
            elif tecla == pygame.K_e:
                self.interactuar()
        elif self.estado == 'navegacion' and tecla == pygame.K_e:
            if self.barco_x >= 3020:
                self.fundir('llegada')
            elif any(abs(self.barco_x-x) < 160 for x in (180, 700, 1520, 2280, 2780)):
                self.vela = not self.vela
                self.notificar('Vela desplegada: avance rápido.' if self.vela else 'Vela recogida: avance lento y abrigo junto a las rocas.', 2.)
            else:
                self.notificar('Cambia la vela junto a las señales doradas de abrigo.', 2.)
        elif self.estado == 'fallo' and tecla in (pygame.K_r, pygame.K_RETURN):
            self.iniciar_navegacion()

    def patrullas(self):
        return [(1040 + math.sin(self.nav_t*.65)*65, (self.nav_t % 9) < 5),
                (1920 + math.sin(self.nav_t*.55+1)*65, ((self.nav_t+3) % 10) < 5)]

    def a_cubierto(self):
        return not self.vela and any(abs(self.barco_x-x) < 110 for x in (700, 1520))











    def actualizar(self, dt, teclas=None):
        dt = max(0., min(float(dt), .05))
        if self.ayuda or self.solicita_salir:
            return
        self.tiempo += dt
        self.aviso_t = max(0., self.aviso_t-dt)
        if self.estado == 'fundido':
            self.fundido_t += dt
            if self.fundido_t >= .65:
                destino = self.destino
                if destino == 'exploracion': self.entrar_juego(0, 'patio', 180)
                elif destino == 'provisiones': self.entrar_juego(8, 'almacen', 240)
                elif destino == 'defensa': self.entrar_juego(11, 'patio', 1320)
                elif destino == 'navegacion': self.iniciar_navegacion()
                elif destino == 'fin': self.terminada = True
                else: self.cine(destino)
            return
        if self.estado == 'cine':
            self.cine_t += dt; return
        teclas = pygame.key.get_pressed() if teclas is None else teclas
        direccion = int(bool(teclas[pygame.K_d] or teclas[pygame.K_RIGHT])) - int(bool(teclas[pygame.K_a] or teclas[pygame.K_LEFT]))
        if self.estado == 'juego':
            if self.dialogo:
                self.caminando = False; return
            previo = self.x
            self.x = max(55., min(self.ancho*2-55., self.x + direccion*170*dt))
            self.caminando = abs(self.x-previo) > .001
            self.distancia += abs(self.x-previo)
            if direccion: self.direccion = direccion
            self.camara = max(0., min(self.x-self.ancho/2, self.ancho))
            for actor in self.relevos:
                diferencia = actor['destino']-actor['x']
                actor['direccion'] = 1 if diferencia > 0 else -1
                actor['moviendo'] = abs(diferencia) > 2
                actor['x'] += max(-95*dt, min(95*dt, diferencia))
        elif self.estado == 'navegacion':
            self.nav_t += dt
            velocidad = 210 if self.vela else 56
            self.barco_x = max(90., min(3090., self.barco_x + direccion*velocidad*dt))
            self.camara = max(0., min(self.barco_x-self.ancho/2, 3200-self.ancho))
            peligro = any(activa and abs(self.barco_x-x) < 175 for x, activa in self.patrullas())
            self.alerta = min(1., self.alerta + dt*1.15) if peligro and not self.a_cubierto() else max(0., self.alerta-dt*1.7)
            if self.alerta >= 1:
                self.fallar('Una patrulla ha descubierto la embarcación.'); return
            if self.vela and direccion and any(abs(self.barco_x-x) < 52 for x in (2460, 2700)):
                self.fallar('El bote ha encallado. Recoge la vela antes del paso de rocas.'); return
            for marca, texto in [(480, 'Tripulante: una luz a estribor. Espera junto a las rocas y observa la vigilancia.'),
                                 (2200, 'Davos: recoged la vela antes de las rocas bajas. Atravesaremos el paso lentamente.')]:
                if self.barco_x > marca and marca not in self.nav_avisos:
                    self.nav_avisos.add(marca); self.notificar(texto, 6.)

    def fallar(self, razon):
        self.estado, self.motivo_fallo = 'fallo', razon

    def texto(self, pantalla, texto, x, y, fuente=None, color=BLANCO, ancho=None):
        fuente = fuente or self.pequena
        lineas = []
        for parrafo in texto.split('\n'):
            linea = ''
            for palabra in parrafo.split():
                prueba = (linea+' '+palabra).strip()
                if ancho and linea and fuente.size(prueba)[0] > ancho:
                    lineas.append(linea); linea = palabra
                else: linea = prueba
            lineas.append(linea)
        for linea in lineas:
            pantalla.blit(fuente.render(linea, True, color), (int(x), int(y)))
            y += fuente.get_linesize()
        return y

    def panel(self, pantalla, rect, opacidad=225):
        im = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
        im.fill((19, 23, 29, opacidad))
        pygame.draw.rect(im, (112, 99, 73, 220), im.get_rect(), 1, border_radius=5)
        pantalla.blit(im, rect[:2])

    def hablar(self, pantalla, quien, texto):
        en_mundo = self.estado == 'juego'
        ancho = self.ancho-76
        lineas, linea = [], ''
        for palabra in texto.split():
            prueba = (linea+' '+palabra).strip()
            if linea and self.fuente.size(prueba)[0] > ancho:
                lineas.append(linea); linea = palabra
            else:
                linea = prueba
        lineas.append(linea)
        alto = max(104, 62+len(lineas)*self.fuente.get_linesize())
        # Durante el juego, el diálogo ocupa la arquitectura sobre los personajes.
        y = 98 if en_mundo else self.alto-alto-14
        self.panel(pantalla,(18,y,self.ancho-36,alto),238)
        self.texto(pantalla,quien or ' ',35,y+10,self.titulo,ORO)
        self.texto(pantalla,'\n'.join(lineas),35,y+38,self.fuente)
        self.texto(pantalla,'ENTER · continuar',self.ancho-170,y+alto-24,color=ORO)

    def dibujar_actor(self, pantalla, nombre, x, altura=120, pose='idle', direccion=1, distancia=0., pie=None):
        proporciones = {'stannis': 1.5, 'capitan_bastion': 1.5,
                        'encargado_almacen': 1.48, 'defensor_bastion': 1.5, 'renly': 1.46}
        altura = round(altura * proporciones.get(nombre, 1.))
        frames = self.r.actor(nombre, pose, altura)
        if not frames: return
        indice = int(distancia/26) % len(frames) if pose == 'walk' else 0
        im, cx, base = frames[indice]
        if direccion < 0:
            im = pygame.transform.flip(im, True, False); cx = im.get_width()-cx
        pantalla.blit(im, (round(x-self.camara-cx), round((pie or self.suelo)-base)))

    def dibujar_objeto(self, pantalla, nombre, x, ancho, pie=None, alto=None):
        im = self.r.objeto(nombre, ancho, alto)
        if im is not None:
            pantalla.blit(im, im.get_rect(midbottom=(round(x-self.camara), round(pie or self.suelo))))

    def marcador(self, pantalla, x, y, texto=None):
        sx = x-self.camara
        if 25 < sx < self.ancho-25:
            pygame.draw.polygon(pantalla, ORO, [(sx,y+6),(sx-5,y),(sx,y-6),(sx+5,y)])
            if texto:
                im = self.pequena.render(texto, True, BLANCO)
                rect = im.get_rect(center=(round(sx), round(y-22)))
                rect.x = max(10, min(self.ancho-rect.width-10, rect.x))
                self.panel(pantalla, (rect.x-8, rect.y-4, rect.width+16, rect.height+8))
                pantalla.blit(im, rect)
        else:
            sx = 18 if sx <= 25 else self.ancho-18
            signe = -1 if sx == 18 else 1
            pygame.draw.polygon(pantalla, ORO, [(sx+signe*6,130),(sx-signe*3,124),(sx-signe*3,136)])

    def dibujar_tierra(self, pantalla):
        fondo = {'patio':'patio_bastion', 'almacen':'almacen_bastion', 'murallas':'murallas_bastion'}[self.zona]
        pantalla.blit(self.r.fondo(fondo), (-round(self.camara), 0))
        despues = self.etapa >= 8
        if self.zona == 'patio':
            self.dibujar_actor(pantalla, 'defensor_bastion', 760, 130, 'sit', -1, pie=self.suelo-22)
            self.dibujar_actor(pantalla, 'renly', 1260, 72, direccion=-1, pie=self.suelo-10)
            self.dibujar_actor(pantalla, 'capitan_bastion', 1500, 118, direccion=-1, pie=self.suelo-14)
            if despues:
                for x in (820, 1210):
                    self.dibujar_objeto(pantalla, 'olla_raciones', x, 48, pie=382)
                self.dibujar_objeto(pantalla, 'saco_cebollas', 510, 42, pie=self.suelo-24)
                self.dibujar_objeto(pantalla, 'barril_pescado', 570, 48, pie=self.suelo-24)
                self.dibujar_actor(pantalla, 'encargado_almacen', 665, 115,
                                   'interact' if 9 in self.repartos else 'idle', pie=self.suelo-24)
                for x in (940, 1120):
                    self.dibujar_actor(pantalla, 'defensor_bastion', x, 130, pie=self.suelo-24)
        elif self.zona == 'almacen':
            self.dibujar_actor(pantalla, 'encargado_almacen', 740, 116, direccion=-1, pie=self.suelo-18)
            if despues:
                for x in (1040, 1140, 1240): self.dibujar_objeto(pantalla, 'saco_cebollas', x, 42, pie=self.suelo-24)
                for x in (1330, 1420): self.dibujar_objeto(pantalla, 'barril_pescado', x, 48, pie=self.suelo-24)
        else:
            self.dibujar_actor(pantalla, 'defensor_bastion', 350, 137, pie=self.suelo-24)
            if self.etapa <= 6:
                self.dibujar_actor(pantalla, 'defensor_bastion', 1000, 137, 'tired', pie=self.suelo-24)
            self.dibujar_actor(pantalla, 'defensor_bastion', 1670, 137, direccion=-1, pie=self.suelo-24)
            if self.etapa >= 12:
                self.dibujar_actor(pantalla, 'capitan_bastion', 1000, 118, direccion=-1)
            for a in self.relevos:
                pose = 'walk' if a.get('moviendo') else a['pose']
                self.dibujar_actor(pantalla, 'defensor_bastion', (1240 if self.etapa>=12 and a['destino']==1000 else a['x']), 137, pose,
                                   a.get('direccion',1), self.tiempo*95, pie=self.suelo-24)
        self.dibujar_actor(pantalla, 'stannis', self.x, 122,
                           'walk' if self.caminando else 'idle', self.direccion, self.distancia)
        self.panel(pantalla, (16, 14, self.ancho-32, 68))
        self.texto(pantalla, 'VI · El Asedio de Bastión de Tormentas', 30, 22, self.titulo, ORO)
        self.texto(pantalla, TAREAS[self.etapa][3], 30, 52, ancho=self.ancho-220)
        self.texto(pantalla, 'H · ayuda   ESC · menú', self.ancho-185, 53)
        punto = self.punto_actual()
        if punto and not self.dialogo:
            self.marcador(pantalla, punto[0], self.suelo-150,
                          'E · '+punto[1] if abs(self.x-punto[0]) <= 90 else None)
        if self.dialogo:
            self.hablar(pantalla, *self.dialogo['lineas'][self.dialogo['indice']])

    def dibujar_mar(self, pantalla):
        pantalla.blit(self.r.fondo('mar_bloqueo', 3200), (-round(self.camara),0))
        agua = self.alto-80
        for x, activa in self.patrullas():
            if activa:
                cono = pygame.Surface((self.ancho,self.alto), pygame.SRCALPHA)
                sx = round(x-self.camara)
                pygame.draw.polygon(cono, (222,190,104,54), [(sx,agua-140),(sx-175,agua+20),(sx+175,agua+20)])
                pantalla.blit(cono,(0,0))
            self.dibujar_objeto(pantalla, 'patrulla_redwyne', x, 215, pie=agua-65)
        for x in (700, 1520): self.dibujar_objeto(pantalla, 'rocas_altas', x, 145, pie=agua+10)
        for x in (2460, 2700): self.dibujar_objeto(pantalla, 'rocas_bajas', x, 100, pie=agua+28)
        nombre = 'bote_davos_vela' if self.vela else 'bote_davos_recogida'
        self.dibujar_objeto(pantalla, nombre, self.barco_x, 235, pie=agua+20+math.sin(self.nav_t*2)*2)
        for x in (180, 700, 1520, 2280, 2780):
            if abs(self.barco_x-x) < 160:
                self.marcador(pantalla, x, agua-170, 'E · '+('recoger vela' if self.vela else 'desplegar vela'))
        if self.barco_x >= 2900:
            self.marcador(pantalla, 3050, agua-125, 'E · desembarcar' if self.barco_x>=3020 else 'Desembarcadero')
        self.panel(pantalla, (16,14,self.ancho-32,81))
        self.texto(pantalla, 'Davos · Entre las luces del bloqueo', 30,22,self.titulo,ORO)
        self.texto(pantalla, 'Alcanza el desembarcadero sin alertar al bloqueo',30,49)
        self.texto(pantalla, ('Vela desplegada' if self.vela else 'Vela recogida') +
                   (' · A cubierto' if self.a_cubierto() else ''),30,71,color=ORO)
        pygame.draw.rect(pantalla,(58,53,48),(self.ancho-195,55,160,10),border_radius=3)
        pygame.draw.rect(pantalla,(216,124,78),(self.ancho-195,55,round(160*self.alerta),10),border_radius=3)
        self.texto(pantalla,'Alerta',self.ancho-195,30)
        self.texto(pantalla,'H · ayuda',self.ancho-100,73)

    def dibujar(self, pantalla):
        if self.estado == 'fundido':
            pantalla.fill((17,21,28))
            mensaje = {'davos':'Una noche posterior...', 'rendicion':'Los días pasan...',
                       'provisiones':'Las provisiones llegan al almacén...', 'fin':'El asedio ha terminado.'}.get(self.destino,'')
            im = self.titulo.render(mensaje,True,ORO)
            pantalla.blit(im,im.get_rect(center=(self.ancho//2,self.alto//2)))
            return
        if self.estado == 'cine':
            fondo, quien, texto = self.planos[self.indice]
            pantalla.blit(self.r.fondo(fondo),(0,0))
            self.hablar(pantalla,quien,texto)
            self.texto(pantalla,'ESC · menú',self.ancho-100,12)
        elif self.estado == 'juego':
            self.dibujar_tierra(pantalla)
        elif self.estado in ('navegacion','fallo'):
            self.dibujar_mar(pantalla)
            if self.estado == 'fallo':
                self.panel(pantalla,(100,175,self.ancho-200,150),245)
                self.texto(pantalla,'El bloqueo nos ha detenido',125,193,self.titulo,ORO)
                self.texto(pantalla,self.motivo_fallo,125,230,ancho=self.ancho-250)
                self.texto(pantalla,'R / ENTER · Reintentar sólo la navegación     ESC · menú',125,282)
        if self.aviso_t > 0 and self.estado in ('juego','navegacion') and not self.dialogo:
            y_aviso = self.alto-62 if self.estado == 'navegacion' else 96
            self.panel(pantalla,(25,y_aviso,self.ancho-50,49))
            self.texto(pantalla,self.aviso,36,y_aviso+6,ancho=self.ancho-80)
        if self.r.faltantes:
            self.texto(pantalla,f'Faltan {len(self.r.faltantes)} recursos · revisa las rutas de instalación',20,104,color=(245,166,130))
        if self.ayuda:
            self.panel(pantalla,(100,130,self.ancho-200,280),246)
            mar = self.estado in ('navegacion','fallo')
            self.texto(pantalla,'ATRAVESAR EL BLOQUEO' if mar else 'DEFENDER BASTIÓN',125,151,self.titulo,ORO)
            lineas = (['A / D o flechas · Avanzar y retroceder',
                       'E · Cambiar la vela en las señales de abrigo',
                       'Espera a que desaparezca la luz de vigilancia para cruzar.',
                       'Vela recogida · Avance lento; abrigo junto a rocas altas.',
                       'Recoge la vela antes de atravesar las rocas bajas.',
                       'E · Desembarcar al final; R · Reintentar si fallas.'] if mar else
                      ['A / D o flechas · Caminar', 'E · Hablar, impartir órdenes y usar accesos',
                       'ENTER / ESPACIO · Avanzar los diálogos',
                       'Sigue el marcador dorado y el objetivo superior.',
                       'H / F1 · Consultar esta ayuda; ESC · Menú'])
            for i,t in enumerate(lineas): self.texto(pantalla,t,125,195+i*25,ancho=self.ancho-250)
            self.texto(pantalla,'ENTER · continuar',125,375,color=ORO)
