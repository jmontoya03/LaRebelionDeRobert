"""Montaje del epílogo: diálogos manuales, silencios temporizados y créditos."""
from pathlib import Path
import pygame
from src.scenes.capitulo5 import ORO, BLANCO
from src.scenes.capitulo6 import Capitulo6Scene
from src.data.epilogo_config import (
    PLANOS, CARPETA_FONDOS, TAMANO, DURACION_FUNDIDO, PAUSA_ENTRADA,
    CREDITOS, DURACION_CREDITO,
)

RAIZ = Path(__file__).resolve().parents[2]


class EpilogoScene:
    # Reutilizar los mismos métodos de cinemática de los capítulos VI y VII.
    texto = Capitulo6Scene.texto
    panel = Capitulo6Scene.panel
    hablar = Capitulo6Scene.hablar

    def __init__(self, ancho, alto):
        self.ancho, self.alto = ancho, alto
        self.fuente = pygame.font.SysFont('Georgia', 18)
        self.pequena = pygame.font.SysFont('Arial', 16)
        self.titulo = pygame.font.SysFont('Georgia', 20, bold=True)
        self.titulo_creditos = pygame.font.SysFont('Georgia', 30, bold=True)
        self.fondos = {}
        self.reiniciar()

    def reiniciar(self):
        self.terminada = self.solicita_salir = self.ayuda = False
        self.estado = 'cine'
        self.indice = 0
        self.tiempo = 0.0
        self.fundido_t = 0.0
        self.credito = 0
        self._fondo(PLANOS[0]['imagen'])

    def _fondo(self, nombre):
        if nombre not in self.fondos:
            ruta = RAIZ / CARPETA_FONDOS / (nombre + '.png')
            im = pygame.image.load(str(ruta)).convert()
            if im.get_size() != TAMANO:
                raise ValueError(f'{ruta}: se esperan {TAMANO}, se encontró {im.get_size()}')
            self.fondos[nombre] = (im if (self.ancho, self.alto) == TAMANO else
                pygame.transform.smoothscale(im, (self.ancho, self.alto)))
        return self.fondos[nombre]

    def avanzar(self):
        if self.estado not in ('cine', 'creditos') or self.tiempo < PAUSA_ENTRADA:
            return
        if self.estado == 'creditos':
            self.credito += 1
            self.tiempo = 0.0
            if self.credito >= len(CREDITOS):
                self.terminada = True
            return
        siguiente = self.indice + 1
        if siguiente >= len(PLANOS):
            self.estado = 'salida'
            self.fundido_t = 0.0
        else:
            self._fondo(PLANOS[siguiente]['imagen'])
            self.indice = siguiente
            self.tiempo = 0.0

    def manejar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return
        if evento.key == pygame.K_ESCAPE:
            if self.ayuda:
                self.ayuda = False
            else:
                self.solicita_salir = True
        elif evento.key in (pygame.K_h, pygame.K_F1):
            self.ayuda = not self.ayuda
        elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.ayuda:
                self.ayuda = False
            else:
                self.avanzar()

    def actualizar(self, dt):
        if self.ayuda or self.terminada or self.solicita_salir:
            return
        dt = max(0.0, float(dt))
        self.tiempo += dt
        if self.estado == 'salida':
            self.fundido_t += dt
            if self.fundido_t >= DURACION_FUNDIDO:
                self.estado = 'creditos'
                self.credito = 0
                self.tiempo = 0.0
        elif self.estado == 'creditos':
            if self.tiempo >= DURACION_CREDITO:
                self.avanzar()
        elif PLANOS[self.indice]['duracion']:
            if self.tiempo >= PLANOS[self.indice]['duracion']:
                self.avanzar()

    def dibujar(self, pantalla):
        if self.estado == 'creditos':
            pantalla.fill((18, 21, 28))
            a, b = CREDITOS[min(self.credito, len(CREDITOS)-1)]
            for texto, fuente, color, y in (
                    (a, self.titulo_creditos, ORO, self.alto//2-25),
                    (b, self.fuente, BLANCO, self.alto//2+28)):
                im = fuente.render(texto, True, color)
                pantalla.blit(im, im.get_rect(center=(self.ancho//2, y)))
            im = self.pequena.render('ENTER: continuar · ESC: menú', True, (180,181,185))
            pantalla.blit(im, im.get_rect(center=(self.ancho//2,self.alto-35)))
        else:
            plano = PLANOS[self.indice]
            pantalla.blit(self._fondo(plano['imagen']), (0,0))
            if self.estado == 'salida':
                velo = pygame.Surface((self.ancho,self.alto))
                velo.fill((18,21,28))
                velo.set_alpha(min(255,round(255*self.fundido_t/DURACION_FUNDIDO)))
                pantalla.blit(velo,(0,0))
            else:
                if plano['texto'] and not self.ayuda:
                    self.hablar(pantalla,plano['nombre'],plano['texto'])
        if self.ayuda:
            self.hablar(pantalla,'CONTROLES DEL EPÍLOGO',
                'ENTER o ESPACIO: continuar. Los planos sin diálogo y los créditos avanzan automáticamente. H / F1: cerrar ayuda. ESC: menú.')
