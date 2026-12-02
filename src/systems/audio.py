"""Música y tres efectos; el juego también funciona sin dispositivo de audio."""
from pathlib import Path
import pygame

RAIZ = Path(__file__).resolve().parents[2]
VOLUMEN_MUSICA = 0.22
VOLUMEN_EFECTOS = 0.55


class AudioSystem:
    def __init__(self):
        self.efectos = {}
        self.ultimos = {}
        self.iniciado = False
        self.volumen_actual = None
        self.avisos = []

    def iniciar(self):
        if self.iniciado:
            return
        self.iniciado = True
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            pygame.mixer.set_num_channels(max(16, pygame.mixer.get_num_channels()))
        except pygame.error:
            self.avisos.append('No hay dispositivo de audio; se continúa sin sonido.')
            return
        base = RAIZ/'assets/audio'
        for nombre in ('espada', 'martillo', 'justas'):
            try:
                sonido = pygame.mixer.Sound(str(base/(nombre+'.wav')))
                sonido.set_volume(VOLUMEN_EFECTOS)
                self.efectos[nombre] = sonido
            except (pygame.error, OSError):
                self.avisos.append('Falta el efecto '+nombre)
        try:
            ruta_musica = base/'ambiente.wav'
            # Reconocer un MP3 renombrado como .wav sin modificar el archivo.
            with ruta_musica.open('rb') as archivo:
                cabecera = archivo.read(12)
            es_mp3 = (cabecera.startswith(b'ID3') or
                      (len(cabecera) >= 2 and cabecera[0] == 0xff
                       and cabecera[1] & 0xe0 == 0xe0))
            if es_mp3:
                pygame.mixer.music.load(str(ruta_musica), 'mp3')
            else:
                pygame.mixer.music.load(str(ruta_musica))
            pygame.mixer.music.set_volume(VOLUMEN_MUSICA)
            pygame.mixer.music.play(-1, fade_ms=1400)
            self.volumen_actual = VOLUMEN_MUSICA
        except (pygame.error, OSError):
            self.avisos.append('No se pudo cargar la música ambiental.')
        for aviso in self.avisos:
            print('[Audio]', aviso)

    def reproducir(self, nombre):
        if not pygame.mixer.get_init():
            return
        sonido = self.efectos.get(nombre)
        if sonido is None:
            return
        ahora = pygame.time.get_ticks()
        # Evitar que varias colisiones del mismo instante saturen el volumen.
        if ahora-self.ultimos.get(nombre, -1000) < 90:
            return
        self.ultimos[nombre] = ahora
        sonido.play()

    def actualizar(self, lectura=False):
        if not pygame.mixer.get_init() or self.volumen_actual is None:
            return
        volumen = VOLUMEN_MUSICA*.65 if lectura else VOLUMEN_MUSICA
        if volumen != self.volumen_actual:
            pygame.mixer.music.set_volume(volumen)
            self.volumen_actual = volumen


audio = AudioSystem()
