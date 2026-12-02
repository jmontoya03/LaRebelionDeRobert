"""Capítulo V: exploración narrativa, acciones guionizadas y cinemáticas."""
from pathlib import Path
import pygame

from src.data.capitulo5_config import DIALOGOS

RAIZ = Path(__file__).resolve().parents[2]
ORO = (220, 185, 120)
BLANCO = (238, 234, 224)
FONDOS = ('campamento_lannister', 'salon_trono', 'corredor_fortaleza',
          'accesos_ciudad', 'mercado_saqueo', 'calle_fortaleza', 'corredor_servicio')


class Recursos:
    def __init__(self, ancho, alto):
        self.ancho, self.alto = ancho, alto
        self.fondos, self.sprites, self.faltantes = {}, {}, set()

    def fondo(self, nombre):
        if nombre not in self.fondos:
            ruta = RAIZ / 'assets/backgrounds/capitulo_05' / (nombre + '.png')
            if ruta.exists():
                im = pygame.image.load(str(ruta)).convert()
                w = self.ancho * 2 if nombre in FONDOS else self.ancho
                self.fondos[nombre] = pygame.transform.smoothscale(im, (w, self.alto))
            else:
                self.faltantes.add(str(ruta.relative_to(RAIZ)))
                im = pygame.Surface((self.ancho, self.alto))
                im.fill((32, 30, 32))
                self.fondos[nombre] = im
        return self.fondos[nombre]

    def frames(self, personaje, estado, altura):
        clave = (personaje, estado, altura)
        if clave in self.sprites:
            return self.sprites[clave]
        base = RAIZ / 'assets/characters' / personaje
        opciones = [base / 'combat' / estado, base / estado]
        if estado == 'reach':
            opciones.insert(0, base / 'interact')
        rutas = []
        for carpeta in opciones:
            rutas = sorted(carpeta.glob('*.png'))
            if rutas:
                break
        if estado == 'walk' and personaje in ('tywin', 'jaime'):
            # Intercalar los pasos nuevos sin renombrar los cuatro originales.
            orden = {'walk_01': 0, 'walk_05': 1, 'walk_02': 2,
                     'walk_03': 3, 'walk_06': 4, 'walk_04': 5}
            rutas.sort(key=lambda p: (orden.get(p.stem, 99), p.name))
        if not rutas and estado == 'armed':
            rutas = [f for f in [base / 'armed_idle_01.png'] if f.exists()]
        if not rutas and estado == 'idle':
            rutas = sorted(base.glob('idle_*.png'))
        if not rutas and estado != 'idle':
            self.faltantes.add('assets/characters/' + personaje + '/' + estado + '/*.png')
            return self.frames(personaje, 'idle', altura)
        resultado = []
        for i, ruta in enumerate(rutas):
            im = pygame.image.load(str(ruta)).convert_alpha()
            rect = im.get_bounding_rect(min_alpha=32)
            if not rect.width or not rect.height:
                continue
            # Las poses agachadas no deben crecer hasta la altura de reposo.
            factor = ({'attack': .76 if i == 0 else .88,
                       'fall': .70, 'death': .29}.get(estado, 1.))
            h = max(1, round(altura * factor))
            w = max(1, round(rect.width * h / rect.height))
            resultado.append(pygame.transform.smoothscale(im.subsurface(rect), (w, h)))
        if not resultado:
            self.faltantes.add('assets/characters/' + personaje + '/idle/*.png')
        self.sprites[clave] = resultado
        return resultado


class Actor:
    def __init__(self, recursos, nombre, x, altura=140, direccion=1, base_derecha=True):
        self.recursos, self.nombre, self.x = recursos, nombre, float(x)
        self.altura, self.direccion = altura, direccion
        self.base_derecha = base_derecha
        self.estado, self.reloj, self.distancia = 'idle', 0., 0.
        self.suelo = None
        self.visible = True
        self.destino = float(x)
        self.velocidad = 0.

    def pose(self, estado):
        if estado != self.estado:
            self.estado, self.reloj = estado, 0.

    def mover(self, direccion, dt, velocidad=200):
        if direccion:
            self.direccion = 1 if direccion > 0 else -1
            paso = direccion * velocidad * dt
            self.x += paso
            self.distancia += abs(paso)
            self.pose('walk')
        else:
            self.pose('idle')

    def dibujar(self, pantalla, camara, suelo, tiempo):
        if not self.visible:
            return
        suelo = self.suelo if self.suelo is not None else suelo
        frames = self.recursos.frames(self.nombre, self.estado, self.altura)
        if not frames:
            return
        if self.estado in ('walk', 'run'):
            if self.estado == 'walk' and self.nombre in ('tywin', 'jaime') and len(frames) >= 6:
                # Una vuelta completa por 150 píxeles: el ciclo sigue la distancia,
                # se detiene al soltar la tecla y no depende de los FPS.
                indice = int(self.distancia * len(frames) / 150.) % len(frames)
            else:
                indice = int(self.distancia / (23 if self.estado == 'walk' else 34)) % len(frames)
        elif self.estado == 'attack':
            indice = min(len(frames) - 1, int(self.reloj / .25))
        else:
            indice = 0
        im = frames[indice]
        if (self.direccion > 0) != self.base_derecha:
            im = pygame.transform.flip(im, True, False)
        centro = self.x - camara
        # Al atacar, el centro del cuerpo queda detrás del centro de la espada.
        if self.estado == 'attack':
            centro += self.direccion * 22
        pantalla.blit(im, im.get_rect(midbottom=(round(centro), round(suelo))))


class Capitulo5Scene:
    def __init__(self, ancho, alto):
        self.ancho, self.alto = ancho, alto
        self.r = Recursos(ancho, alto)
        self.fuente = pygame.font.SysFont('Georgia', 18)
        self.pequena = pygame.font.SysFont('Arial', 15)
        self.titulo = pygame.font.SysFont('Georgia', 21, bold=True)
        self.reiniciar()

    def reiniciar(self):
        self.terminada = self.solicita_salir = False
        self.ayuda = False
        self.tiempo = 0.
        self.dialogo = None
        self.suelo = self.alto - 62
        self.camara = 0.
        self.cine('marcha')

    def cine(self, nombre):
        self.estado, self.cine_nombre, self.indice = 'cine', nombre, 0
        self.dialogo = None
        d = DIALOGOS
        if nombre == 'marcha':
            self.planos = [('marcha_ned_01', 'Narrador',
                            'Tras la victoria del Tridente, Eddard encabeza la marcha hacia la capital.'),
                           *[('marcha_ned_02', a, b) for a, b in d[1]],
                           ('marcha_ned_03', '', 'Los estandartes del lobo se alejan hacia el sur.')]
        elif nombre == 'puertas':
            self.planos = [('puertas_leon_01', '', 'Las cadenas levantan el rastrillo.'),
                           ('puertas_leon_02', '', 'El ejército de Occidente entra en la ciudad.'),
                           *[('puertas_leon_03', a, b) for a, b in d[4]]]
        elif nombre == 'rey':
            self.planos = [('aerys_final_01', *d[8][0]),
                           ('aerys_final_02', *d[8][1]),
                           ('aerys_final_01', *d[8][2]),
                           ('aerys_final_03', '', 'Jaime desenvaina y cierra la distancia.'),
                           ('aerys_final_04', '', 'La espada alcanza a Aerys por el pecho.'),
                           ('aerys_final_05', '', 'La corona rueda por el suelo. El rey ha muerto.')]
        elif nombre == 'trono':
            self.planos = [('jaime_trono_01', '', 'Poco después, se abren las puertas del salón.'),
                           ('jaime_trono_02', *d[9][0]), ('jaime_trono_02', *d[9][1]),
                           ('jaime_trono_03', *d[9][2]), ('jaime_trono_03', *d[9][3]),
                           ('jaime_trono_04', *d[9][4])]
        else:
            self.planos = [('cierre_capital_01', '', 'Días después, Robert llega a Desembarco del Rey.'),
                           ('cierre_capital_02', *d[10][0]),
                           ('cierre_capital_03', '',
                            'Elia Martell ha sido asesinada. Los cuerpos de sus hijos fueron entregados en capas rojas.'),
                           ('cierre_capital_03', *d[10][1]),
                           ('cierre_capital_02', *d[10][2]),
                           *[('cierre_capital_04', a, b) for a, b in d[10][3:]],
                           ('cierre_capital_05', '', 'Eddard abandona el salón. Tywin permanece junto a los vencedores.'),
                           ('cierre_capital_06', '', 'La capital ha caído. El humo aún se eleva sobre sus calles.')]
        self.cine_t = 0.

    def fin_cine(self):
        siguiente = {'marcha': 'campamento', 'puertas': 'accesos',
                     'rey': 'espera', 'trono': 'cierre'}[self.cine_nombre] if self.cine_nombre != 'cierre' else None
        if siguiente == 'cierre':
            self.cine('cierre')
        elif siguiente:
            self.entrar(siguiente)
        else:
            self.estado = 'fundido'
            self.fundido_t = 0.

    def entrar(self, tramo):
        self.estado, self.tramo = 'juego', tramo
        self.dialogo, self.ayuda = None, False
        self.etapa, self.camara, self.accion = 0, 0., None
        self.mundo = self.ancho * 2
        tywin = tramo in ('campamento', 'accesos', 'mercado', 'calle')
        self.jugador = Actor(self.r, 'tywin' if tywin else 'jaime', 110, 138)
        self.npcs, self.ambiente = [], []
        self.sucesos = []
        self.suelo = self.alto - 62
        if tramo == 'campamento':
            self.fondo = 'campamento_lannister'
            self.npcs = [Actor(self.r, 'mensajero_lannister', 480, 130, -1, False),
                         Actor(self.r, 'capitan_lannister', 1060, 138, -1, False)]
            self.objetivo = 'Habla con el mensajero junto al campamento'
            self.ambiente = [Actor(self.r, 'soldado_lannister', x, 125)
                             for x in (320, 780, 1260)]
        elif tramo in ('consejo', 'ordenes', 'rey', 'espera'):
            self.fondo = 'salon_trono'
            self.npcs = [Actor(self.r, 'aerys', 1480, 133, -1)]
            if tramo == 'consejo':
                self.npcs += [Actor(self.r, 'varys', 1260, 132), Actor(self.r, 'pycelle', 1680, 133, -1)]
            if tramo == 'ordenes':
                self.npcs += [Actor(self.r, 'rossart', 1330, 132)]
            if tramo == 'espera':
                self.npcs[0].pose('death')
                self.npcs[0].direccion = 1
                self.npcs[0].x = 1390
                self.jugador.x = 1100
            self.objetivo = {'consejo': 'Acude ante Aerys', 'ordenes': 'Habla con el rey',
                             'rey': 'Acércate a Aerys', 'espera': 'Explora el salón y acércate al trono'}[tramo]
        elif tramo in ('orden_puertas', 'noticias', 'regreso'):
            self.fondo = 'corredor_fortaleza'
            self.objetivo = {'orden_puertas': 'Entrega la orden al capitán de la guardia',
                             'noticias': 'Regresa junto al rey', 'regreso': 'Regresa al salón del trono'}[tramo]
            if tramo != 'regreso':
                self.npcs = [Actor(self.r, 'capitan_targaryen', 1050, 138, -1)]
            else:
                self.jugador.x, self.jugador.direccion = 1750, -1
        elif tramo == 'accesos':
            self.fondo = 'accesos_ciudad'
            self.npcs = [Actor(self.r, 'capitan_lannister', 1400, 138, -1, False)]
            self.objetivo = 'Alcanza el puesto de mando junto a la puerta'
        elif tramo == 'mercado':
            self.fondo = 'mercado_saqueo'
            self.npcs = [Actor(self.r, 'comerciante', 780, 133, -1, False),
                         Actor(self.r, 'capitan_lannister', 1540, 138, -1, False)]
            self.objetivo = 'Avanza hacia el capitán del mercado'
        elif tramo == 'calle':
            self.fondo = 'calle_fortaleza'
            self.npcs = [Actor(self.r, 'mensajero_lannister', 1440, 132, -1, False)]
            self.objetivo = 'Llega al acceso de la Fortaleza Roja'
        elif tramo == 'persecucion':
            self.fondo = 'corredor_servicio'
            self.npcs = [Actor(self.r, 'rossart', 1120, 132)]
            self.npcs[0].pose('walk')
            self.persecucion_t, self.paso_lateral = 0., False
            self.objetivo = 'Alcanza a Rossart antes de que salga al patio'
        if tramo in ('accesos', 'mercado', 'calle'):
            self.preparar_saqueo(tramo)
        self.r.fondo(self.fondo)

    def preparar_saqueo(self, tramo):
        """Recorridos de una sola pasada en planos detrás del protagonista."""
        if tramo == 'accesos':
            for i, (inicio, destino) in enumerate(((310, 620), (920, 1190), (1470, 1750))):
                a = Actor(self.r, 'soldado_lannister', inicio, 111)
                a.suelo = self.suelo - 29 - 13 * (i % 2)
                a.destino, a.velocidad = destino, 45.
                a.pose('walk')
                self.ambiente.append(a)
            return
        for i, (inicio, umbral) in enumerate(((340, 230), (1050, 910))):
            suelo = self.suelo - (43 if i == 0 else 26)
            soldado = Actor(self.r, 'soldado_lannister', inicio, 108)
            civil = Actor(self.r, 'habitante_' + str(i + 1), inicio + 185, 107)
            soldado.suelo = civil.suelo = suelo
            self.ambiente.extend((soldado, civil))
            self.sucesos.append({'soldado': soldado, 'civil': civil, 'umbral': umbral,
                                 'fase': 'espera', 'tiempo': 0.})

    def actualizar_ambiente(self, dt):
        for a in self.ambiente:
            a.reloj += dt
            if a.velocidad and a.visible:
                diferencia = a.destino - a.x
                paso = min(abs(diferencia), a.velocidad * dt)
                direccion = 1 if diferencia >= 0 else -1
                a.direccion = direccion
                a.x += direccion * paso
                a.distancia += paso
                if abs(a.destino - a.x) < .01:
                    a.velocidad = 0.
                    if a.estado == 'run':
                        a.visible = False
                    else:
                        a.pose('idle')
        for evento in self.sucesos:
            soldado, civil = evento['soldado'], evento['civil']
            if evento['fase'] == 'espera':
                if self.jugador.x < evento['umbral']:
                    continue
                evento['fase'], evento['tiempo'] = 'huida', 0.
                civil.pose('run')
                civil.destino, civil.velocidad = self.mundo + 160., 145.
                soldado.pose('walk')
                soldado.destino, soldado.velocidad = soldado.x + 90., 48.
            else:
                evento['tiempo'] += dt
            # El soldado se detiene junto a una casa cuando el civil ya se alejó.
            # El corte se reproduce una vez, en lugar de atacar sin fin en vacío.
            if evento['fase'] == 'huida' and evento['tiempo'] >= 2.:
                soldado.velocidad = 0.
                soldado.pose('attack')
                evento['fase'], evento['tiempo'] = 'corte', 0.
            elif evento['fase'] == 'corte' and evento['tiempo'] >= .55:
                soldado.pose('idle')
                evento['fase'] = 'terminado'
        # No permitir que un corredor atraviese otra figura del mismo plano.
        planos = {}
        for a in self.ambiente:
            if a.visible:
                planos.setdefault(a.suelo, []).append(a)
        for actores in planos.values():
            actores.sort(key=lambda a: a.x)
            for atras, delante in zip(actores, actores[1:]):
                if atras.velocidad > 0 and delante.x - atras.x < 105:
                    atras.x = delante.x - 105

    def hablar(self, lineas, despues):
        self.jugador.pose('idle')
        self.dialogo, self.di, self.despues = list(lineas), 0, despues

    def avanzar_dialogo(self):
        self.di += 1
        if self.di >= len(self.dialogo):
            accion = self.despues
            self.dialogo = None
            self.resolver(accion)

    def resolver(self, accion):
        if accion.startswith('ir:'):
            self.entrar(accion[3:])
        elif accion.startswith('cine:'):
            self.cine(accion[5:])
        elif accion == 'oficiales':
            self.etapa = 1
            self.objetivo = 'Reúnete con el capitán y decide la marcha'
        elif accion == 'marcha':
            self.etapa = 2
            self.objetivo = 'Da la orden de marcha en el punto de reunión'
        elif accion in ('comerciante', 'rossart'):
            self.accion = accion
            self.accion_t = 0.
            self.jugador.pose('attack')
            self.npcs[0].pose('reach' if accion == 'comerciante' else 'fall')
        elif accion == 'salida':
            self.etapa = 1
            self.objetivo = 'Continúa hacia el salón del trono'

    def punto(self):
        t, e = self.tramo, self.etapa
        if t == 'campamento':
            return ((480, 'Hablar con el mensajero') if e == 0 else
                    (1060, 'Hablar con el capitán') if e == 1 else (1650, 'Dar la orden de marcha'))
        if t in ('consejo', 'ordenes', 'rey'):
            return 1400, 'Hablar con Aerys' if t != 'rey' else 'Acercarte al rey'
        if t == 'espera':
            return 1510, 'Esperar junto al trono'
        if t == 'orden_puertas':
            return 1050, 'Entregar la orden'
        if t == 'noticias':
            return (1050, 'Escuchar al capitán') if e == 0 else (1790, 'Entrar al salón')
        if t == 'regreso':
            return 120, 'Entrar al salón del trono'
        if t == 'accesos':
            return 1400, 'Hablar con el capitán'
        if t == 'mercado':
            return (780, 'Escuchar al comerciante') if e == 0 else (1540, 'Hablar con el capitán')
        if t == 'calle':
            return 1440, 'Escuchar al mensajero'
        if t == 'persecucion':
            if not self.paso_lateral:
                return 820, 'Tomar el corredor lateral'
            return self.npcs[0].x, 'Detener a Rossart'
        return None

    def interactuar(self):
        p = self.punto()
        if not p or abs(self.jugador.x - p[0]) > 115:
            return
        t, e, d = self.tramo, self.etapa, DIALOGOS
        if t == 'campamento':
            if e == 0:
                self.hablar(d[2][:3], 'oficiales')
            elif e == 1:
                self.hablar(d[2][3:7], 'marcha')
            else:
                self.jugador.pose('orders')
                self.accion, self.accion_t = 'marcha', 0.
        elif t == 'consejo':
            self.hablar(d[3][:-2], 'ir:orden_puertas')
        elif t == 'orden_puertas':
            self.hablar(d[3][-2:], 'cine:puertas')
        elif t == 'accesos':
            self.hablar(d[5][:2], 'ir:mercado')
        elif t == 'mercado':
            if e == 0:
                self.hablar(d[5][2:5], 'comerciante')
            else:
                self.hablar(d[5][5:7], 'ir:calle')
        elif t == 'calle':
            self.hablar(d[5][7:], 'ir:noticias')
        elif t == 'noticias':
            if e == 0:
                self.hablar(d[6][:1], 'salida')
            else:
                self.entrar('ordenes')
        elif t == 'ordenes':
            self.hablar(d[6][1:], 'ir:persecucion')
        elif t == 'persecucion':
            if not self.paso_lateral:
                self.paso_lateral = True
                self.jugador.x = 1040
            else:
                self.jugador.x = self.npcs[0].x - 75
                self.hablar(d[7], 'rossart')
        elif t == 'regreso':
            self.entrar('rey')
        elif t == 'rey':
            self.cine('rey')
        elif t == 'espera':
            self.estado, self.espera_t = 'espera', 0.

    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return
        if evento.key == pygame.K_ESCAPE:
            self.solicita_salir = True
            return
        if self.estado == 'cine':
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE) and self.cine_t >= .18:
                self.indice += 1
                self.cine_t = 0.
                if self.indice == len(self.planos):
                    self.fin_cine()
            return
        if self.estado == 'fallo':
            if evento.key in (pygame.K_RETURN, pygame.K_r):
                self.entrar('persecucion')
            return
        if self.estado != 'juego' or self.accion:
            return
        if self.ayuda:
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_h, pygame.K_F1):
                self.ayuda = False
            return
        if self.dialogo:
            if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.avanzar_dialogo()
            return
        if evento.key in (pygame.K_h, pygame.K_F1):
            self.ayuda = True
        elif evento.key == pygame.K_e:
            self.interactuar()

    def actualizar(self, dt):
        dt = min(.05, max(0., float(dt)))
        self.tiempo += dt
        if self.solicita_salir or self.terminada:
            return
        if self.estado == 'cine':
            self.cine_t += dt
            return
        if self.estado == 'fundido':
            self.fundido_t += dt
            self.terminada = self.fundido_t >= 1.
            return
        if self.estado == 'espera':
            self.espera_t += dt
            if self.espera_t >= 1.2:
                self.cine('trono')
            return
        if self.estado != 'juego' or self.ayuda:
            return
        self.actualizar_ambiente(dt)
        if self.dialogo:
            return
        for a in [self.jugador, *self.npcs]:
            a.reloj += dt
        if self.accion:
            self.accion_t += dt
            if self.accion == 'marcha':
                for a in self.ambiente:
                    a.pose('walk')
                    a.x += 65 * dt
                    a.distancia += 65 * dt
                if self.accion_t >= 1.:
                    self.hablar(DIALOGOS[2][-1:], 'ir:consejo')
                    self.accion = None
            else:
                victime = self.npcs[0]
                victime.pose('reach' if self.accion == 'comerciante' and self.accion_t < .15
                             else 'fall' if self.accion_t < .85 else 'death')
                if self.accion_t >= .65:
                    self.jugador.pose('armed')
                if self.accion_t >= 1.8:
                    if self.accion == 'rossart':
                        self.entrar('regreso')
                    else:
                        self.accion = None
                        self.etapa = 1
                        self.objetivo = 'Continúa hacia el capitán del mercado'
            return
        teclas = pygame.key.get_pressed()
        direccion = int(teclas[pygame.K_d] or teclas[pygame.K_RIGHT]) - int(teclas[pygame.K_a] or teclas[pygame.K_LEFT])
        self.jugador.mover(direccion, dt)
        self.jugador.x = max(55., min(self.mundo - 55., self.jugador.x))
        if self.tramo == 'persecucion':
            self.persecucion_t += dt
            r = self.npcs[0]
            r.x += 48 * dt
            r.distancia += 48 * dt
            if not self.paso_lateral:
                self.jugador.x = min(870., self.jugador.x)
            if r.x >= self.mundo - 60 or self.persecucion_t >= 29:
                self.estado = 'fallo'
        if self.tramo == 'mercado' and self.etapa == 0 and self.jugador.x >= 675:
            self.jugador.x = 675
            self.hablar(DIALOGOS[5][2:5], 'comerciante')
        self.camara = max(0., min(self.mundo - self.ancho, self.jugador.x - self.ancho * .42))

    def texto_lineas(self, texto, ancho, fuente=None):
        fuente = fuente or self.fuente
        lineas, actual = [], ''
        for palabra in texto.split():
            prueba = (actual + ' ' + palabra).strip()
            if actual and fuente.size(prueba)[0] > ancho:
                lineas.append(actual)
                actual = palabra
            else:
                actual = prueba
        if actual:
            lineas.append(actual)
        return lineas

    def panel(self, pantalla, nombre, texto, pie='ENTER / ESPACIO: continuar'):
        lineas = self.texto_lineas(texto, self.ancho - 90)
        h = max(112, 65 + len(lineas) * 24)
        panel = pygame.Surface((self.ancho - 40, h), pygame.SRCALPHA)
        panel.fill((13, 15, 20, 236))
        pygame.draw.rect(panel, ORO, panel.get_rect(), 1, border_radius=5)
        panel.blit(self.fuente.render(nombre, True, ORO), (16, 10))
        for i, linea in enumerate(lineas):
            panel.blit(self.fuente.render(linea, True, BLANCO), (16, 36 + 24 * i))
        panel.blit(self.pequena.render(pie, True, (180, 181, 185)), (16, h - 22))
        pantalla.blit(panel, (20, self.alto - h - 12))

    def dibujar(self, pantalla):
        pantalla.fill((20, 23, 29))
        if self.estado in ('cine', 'fundido'):
            nombre, quien, texto = self.planos[min(self.indice, len(self.planos) - 1)]
            pantalla.blit(self.r.fondo(nombre), (0, 0))
            if self.estado == 'cine':
                self.panel(pantalla, quien, texto)
            else:
                velo = pygame.Surface((self.ancho, self.alto))
                velo.fill((0, 0, 0))
                velo.set_alpha(min(255, round(255 * self.fundido_t)))
                pantalla.blit(velo, (0, 0))
            return
        pantalla.blit(self.r.fondo(self.fondo), (-round(self.camara), 0))
        for a in sorted(self.ambiente, key=lambda a: a.suelo if a.suelo is not None else self.suelo - 20):
            a.dibujar(pantalla, self.camara, self.suelo - 20, self.tiempo)
        for a in [*self.npcs, self.jugador]:
            a.dibujar(pantalla, self.camara, self.suelo, self.tiempo)
        objetivo = self.texto_lineas(self.objetivo, min(366, self.ancho - 60), self.pequena)
        p = pygame.Surface((min(390, self.ancho - 36), 34 + 18 * len(objetivo)), pygame.SRCALPHA)
        p.fill((13, 15, 20, 218))
        pygame.draw.rect(p, ORO, p.get_rect(), 1)
        personaje = 'TYWIN' if self.jugador.nombre == 'tywin' else 'JAIME'
        p.blit(self.pequena.render('CAPÍTULO V · ' + personaje, True, ORO), (12, 7))
        for i, linea in enumerate(objetivo):
            p.blit(self.pequena.render(linea, True, BLANCO), (12, 27 + 18 * i))
        pantalla.blit(p, (18, 14))
        if not self.dialogo and not self.ayuda:
            ayuda = self.pequena.render('H: controles', True, (205, 199, 185))
            base_ayuda = pygame.Surface((ayuda.get_width() + 16, 25), pygame.SRCALPHA)
            base_ayuda.fill((13, 15, 20, 210))
            base_ayuda.blit(ayuda, (8, 4))
            pantalla.blit(base_ayuda, (self.ancho - base_ayuda.get_width() - 18, 14))
        if self.tramo == 'persecucion' and not self.paso_lateral:
            x = round(930 - self.camara)
            etiqueta = self.pequena.render('Puerta cerrada · paso lateral a la izquierda', True, ORO)
            pantalla.blit(etiqueta, (max(20, x - 220), self.suelo - 190))
        if self.tramo == 'persecucion' and self.estado == 'juego':
            etiqueta = self.pequena.render('Rossart se dirige al patio', True, ORO)
            pantalla.blit(etiqueta, (self.ancho - etiqueta.get_width() - 20, 50))
        if self.dialogo:
            self.panel(pantalla, *self.dialogo[self.di])
        elif self.ayuda:
            self.panel(pantalla, 'CONTROLES',
                       'A/D o flechas: desplazarte. E: hablar, dar órdenes o activar acciones señaladas. '
                       'ENTER o ESPACIO: avanzar diálogos. ESC: menú. No hay combate libre en este capítulo.',
                       'H / ENTER: cerrar')
        elif self.estado == 'fallo':
            self.panel(pantalla, 'ROSSART HA ESCAPADO',
                       'La orden ha salido de la fortaleza. Repite únicamente esta persecución.',
                       'ENTER / R: reintentar · ESC: menú')
        elif self.estado == 'espera':
            self.panel(pantalla, '', 'Los pasos de nuevos soldados resuenan al otro lado de las puertas.', '')
        elif not self.accion:
            punto = self.punto()
            if punto:
                x = max(35, min(self.ancho - 35, round(punto[0] - self.camara)))
                y = self.suelo - 166
                pygame.draw.polygon(pantalla, ORO, [(x, y + 9), (x - 6, y), (x + 6, y)])
                if abs(self.jugador.x - punto[0]) <= 115:
                    texto = self.pequena.render('E — ' + punto[1], True, ORO)
                    panel = pygame.Surface((texto.get_width() + 24, 32), pygame.SRCALPHA)
                    panel.fill((13, 15, 20, 230))
                    panel.blit(texto, (12, 7))
                    pantalla.blit(panel, panel.get_rect(midbottom=(self.ancho // 2, self.alto - 16)))
        if self.r.faltantes:
            aviso = self.pequena.render('Recurso pendiente: ' + sorted(self.r.faltantes)[0], True, (255, 170, 120))
            pantalla.blit(aviso, (18, 14 + p.get_height() + 6))
