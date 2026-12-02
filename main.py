import pygame
import sys

from src.systems.dialogue import DialogueSystem
from src.systems.codex import CodexSystem
from src.core.scene_manager import SceneManager
from src.core.chapter_manager import ChapterManager
from src.scenes.harrenhal import HarrenhalScene
from src.entities.player import Player
from src.systems.objective import ObjectiveSystem
from src.systems.tutorial import TutorialSystem
from src.scenes.banquete import BanqueteScene
from src.scenes.liza import LizaScene
from src.scenes.coronacion import CoronacionScene
from src.systems.hud import HUDSystem
from src.systems.menu import MenuPrincipal
from src.systems.audio import audio
from src.scenes.capitulo2 import Capitulo2Scene
from src.scenes.capitulo3 import Capitulo3Scene
from src.scenes.capitulo4 import Capitulo4Scene
from src.scenes.capitulo5 import Capitulo5Scene
from src.scenes.capitulo6 import Capitulo6Scene
from src.scenes.capitulo7 import Capitulo7Scene
from src.scenes.epilogo import EpilogoScene


pygame.init()
audio.iniciar()

#Sistema de dialogos
dialogo = DialogueSystem()

codice = CodexSystem()

tutorial = TutorialSystem()

hud = HUDSystem()

# Gestor de escenas
gestor = SceneManager()

gestor_capitulos = ChapterManager()
aviso_campana = ""

# Configuración de la Ventana
ANCHO = 960
ALTO = 540
ventana = pygame.display.set_mode((ANCHO, ALTO))
pantalla = pygame.Surface((ANCHO, ALTO)).convert()
pygame.display.set_caption("La Rebelión de Robert · F11: pantalla completa")
pantalla_completa = False
area_presentacion = pygame.Rect(0, 0, ANCHO, ALTO)
boton_ventana = pygame.Rect(ANCHO - 174, ALTO - 29, 164, 23)
fuente_ventana = pygame.font.SysFont("Arial", 15)
superficie_ampliada = None


def posicion_logica(pos):
    x, y = pos
    if not area_presentacion.collidepoint(x, y):
        return (-1, -1)
    return (
        min(ANCHO - 1, int((x - area_presentacion.x) * ANCHO / area_presentacion.width)),
        min(ALTO - 1, int((y - area_presentacion.y) * ALTO / area_presentacion.height))
    )


def posicion_raton():
    return posicion_logica(pygame.mouse.get_pos())


def actualizar_area_presentacion():
    global area_presentacion, superficie_ampliada
    ancho, alto = ventana.get_size()
    escala = min(ancho / ANCHO, alto / ALTO)
    medidas = (max(1, round(ANCHO * escala)), max(1, round(ALTO * escala)))
    area_presentacion = pygame.Rect((0, 0), medidas)
    area_presentacion.center = ventana.get_rect().center
    superficie_ampliada = pygame.Surface(medidas).convert()


def presentar():
    ventana.fill((0, 0, 0))
    if area_presentacion.size == (ANCHO, ALTO):
        ventana.blit(pantalla, area_presentacion)
    else:
        pygame.transform.smoothscale(pantalla, area_presentacion.size, superficie_ampliada)
        ventana.blit(superficie_ampliada, area_presentacion)
    if pantalla_completa:
        escala = area_presentacion.width / ANCHO
        rect = pygame.Rect(
            area_presentacion.x + round(boton_ventana.x * escala),
            area_presentacion.y + round(boton_ventana.y * escala),
            round(boton_ventana.width * escala), round(boton_ventana.height * escala)
        )
        color = (73, 62, 42) if boton_ventana.collidepoint(posicion_raton()) else (25, 29, 36)
        pygame.draw.rect(ventana, color, rect, border_radius=4)
        pygame.draw.rect(ventana, (220, 185, 120), rect, 1, border_radius=4)
        texto = fuente_ventana.render("Volver a ventana · F11", True, (240, 230, 205))
        ventana.blit(texto, texto.get_rect(center=rect.center))
    pygame.display.flip()


def alternar_pantalla_completa():
    global ventana, pantalla_completa, fuente_ventana
    nuevo_estado = not pantalla_completa
    try:
        ventana = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) if nuevo_estado else pygame.display.set_mode((ANCHO, ALTO))
    except pygame.error:
        ventana = pygame.display.set_mode((ANCHO, ALTO))
        pantalla_completa = False
    else:
        pantalla_completa = nuevo_estado
    actualizar_area_presentacion()
    fuente_ventana = pygame.font.SysFont("Arial", max(12, round(15 * area_presentacion.width / ANCHO)))
    presentar()


actualizar_area_presentacion()
codice.posicion_raton = posicion_raton
menu_visual = MenuPrincipal(ANCHO, ALTO)
menu_visual.posicion_raton = posicion_raton

reloj = pygame.time.Clock()
fuente = pygame.font.SysFont("Arial", 24)

# Colores 
NEGRO = (20, 20, 25)
BLANCO = (240, 240, 240)
VERDE = (70, 130, 80)
AZUL = (80, 140, 200)
DORADO = (220, 180, 60)
GRIS = (100, 100, 110)

# Mundo del Juego
ANCHO_MUNDO = 1800

# Suelo
suelo = pygame.Rect(0, 450, ANCHO_MUNDO, 90)

# Crear a Eddard Stark
eddard = Player(100, 310, 55, 140)

# Referencia utilizada por la cámara y las interacciones
jugador = eddard.rect

# Estados utilizados temporalmente por las animaciones
en_suelo = eddard.en_suelo
caminando = eddard.caminando
mirando_derecha = eddard.mirando_derecha

# Cámara
camara_x = 0

# Crear el escenario de Harrenhal
escena_harrenhal = HarrenhalScene(
    ANCHO,
    ALTO,
    ANCHO_MUNDO,
    suelo
)

#Crear el gran salon del banquete
escena_banquete = BanqueteScene(
    ANCHO,
    ALTO
)

# Crear campo de las justas
escena_liza = LizaScene(ANCHO, ALTO)

escena_coronacion = CoronacionScene(ANCHO, ALTO)

escena_capitulo2 = Capitulo2Scene(ANCHO, ALTO)

escena_capitulo3 = Capitulo3Scene(ANCHO, ALTO)
escena_capitulo4 = Capitulo4Scene(ANCHO, ALTO)
escena_capitulo5 = None  # Se carga al entrar, sin ralentizar el menú.
escena_capitulo6 = None
escena_epilogo = None
escena_capitulo7 = None

# Posición que tenía Eddard antes de entrar al salón
posicion_exterior = (100, 310)

#Objetivos narrativos de Harrenhal
objetivos_harrenhal = ObjectiveSystem([
    "Encuentra a Brandon Stark",
    "Asiste al banquete",
    "Participa en las justas",
    "Presencia la coronación de Lyanna"
])

# Referencias a los elementos de Harrenhal
brandon = escena_harrenhal.brandon

#Cargar Imagen de Ned Stark
ALTO_SPRITE = 140
ANCHO_SPRITE = 130

ANCHO_LIENZO = 1200
ALTO_LIENZO = 1600

ANCHO_IMAGEN = 105
ALTO_IMAGEN = 140

def preparar_sprite(ruta):
    
    #Cargar png conservando la transparencia
    imagen = pygame.image.load(ruta).convert_alpha()
    
    #Verificar dimensiones normalizadas
    if imagen.get_size() != (ANCHO_LIENZO, ALTO_LIENZO):
        raise ValueError(
            f"Dimensiones incorrectas en {ruta}: "
            f"{imagen.get_size()}. "
            f"Se esperan 1200 x 1600."
        )
        
    #Reducir el lienzo por igual
    imagen = pygame.transform.smoothscale(
        imagen,
        (ANCHO_IMAGEN, ALTO_IMAGEN)
    )
    
    #Crear superficie común
    superficie = pygame.Surface(
        (ANCHO_SPRITE, ALTO_SPRITE),
        pygame.SRCALPHA
    )
    
    #Centrar el lienzo completo horizontalmente
    posicion_x = (
        ANCHO_SPRITE - ANCHO_IMAGEN
    ) // 2
    
    superficie.blit(
        imagen,
        (posicion_x, 0)
    )
    
    return superficie

# Imagen de reposo
imagen_idle = preparar_sprite(
    "assets/characters/eddard/idle/idle_01.png"
)

# Imagen de salto de Eddard
imagen_salto = preparar_sprite(
    "assets/characters/eddard/jump/jump_01.png"
)

# Imagen de caída de Eddard
imagen_caida = preparar_sprite(
    "assets/characters/eddard/fall/fall_01.png"
)

# Seis imágenes de caminata
frames_walk = []

for numero in range(1, 7):
    ruta = (
        f"assets/characters/eddard/walk/"
        f"walk_{numero:02d}.png"
    )
    
    frames_walk.append(preparar_sprite(ruta))
    
# Variables de animación
frame_actual = 0
tiempo_animacion = 0
intervalo_animacion = 0.20

mirando_derecha = True
caminando = False


#Dirección Inicial
mirando_derecha = True

def _abrir_capitulo(indice):
    global en_suelo, frame_actual, tiempo_animacion, mirando_derecha
    global camara_x, posicion_exterior, caminando, aviso_campana, escena_capitulo5, escena_capitulo6, escena_capitulo7, escena_epilogo
    if not gestor_capitulos.seleccionar(indice):
        aviso_campana = "Ese capítulo está bloqueado o todavía no está implementado."
        return False
    dialogo.activo = False
    codice.activo = False
    tutorial.cerrar()
    aviso_campana = ""
    if indice == 0:
        eddard.reiniciar()
        en_suelo = eddard.en_suelo
        escena_banquete.reiniciar()
        objetivos_harrenhal.reiniciar()
        escena_liza.reiniciar()
        escena_coronacion.reiniciar()
        frame_actual = 0
        tiempo_animacion = 0
        mirando_derecha = True
        caminando = False
        camara_x = 0
        posicion_exterior = (100, 310)
        gestor.cambiar("harrenhal")
        mostrar_tutorial_exploracion()
    elif indice == 1:
        escena_capitulo2.reiniciar()
        gestor.cambiar("capitulo2")
    elif indice == 2:
        escena_capitulo3.reiniciar()
        gestor.cambiar("capitulo3")
    elif indice == 3:
        escena_capitulo4.reiniciar()
        gestor.cambiar("capitulo4")
    elif indice == 4:
        if escena_capitulo5 is None:
            escena_capitulo5 = Capitulo5Scene(ANCHO, ALTO)
        else:
            escena_capitulo5.reiniciar()
        gestor.cambiar("capitulo5")
    elif indice == 5:
        if escena_capitulo6 is None:
            escena_capitulo6 = Capitulo6Scene(ANCHO, ALTO)
        else:
            escena_capitulo6.reiniciar()
        gestor.cambiar("capitulo6")
    elif indice == 6:
        if escena_capitulo7 is None:
            escena_capitulo7 = Capitulo7Scene(ANCHO, ALTO)
        else:
            escena_capitulo7.reiniciar()
        gestor.cambiar("capitulo7")
    elif indice == 7:
        if escena_epilogo is None:
            escena_epilogo = EpilogoScene(ANCHO, ALTO)
        else:
            escena_epilogo.reiniciar()
        gestor.cambiar("epilogo")
    return True


# Cartelas entre capítulos; no requieren pulsar una tecla para continuar.
DURACION_CIERRE_CAPITULO = 3.0
DURACION_INICIO_CAPITULO = 2.7
transicion_capitulo = None


def iniciar_capitulo(indice):
    global transicion_capitulo, aviso_campana
    if not gestor_capitulos.seleccionar(indice):
        aviso_campana = "Ese capítulo está bloqueado o todavía no está implementado."
        return False
    tutorial.cerrar()
    dialogo.activo = False
    codice.activo = False
    transicion_capitulo = {"fase": "inicio", "indice": indice, "tiempo": 0.0}
    gestor.cambiar("transicion_capitulo")
    return True


def completar_y_continuar(indice):
    global transicion_capitulo, aviso_campana
    gestor_capitulos.registrar_completado(indice)
    aviso_campana = gestor_capitulos.aviso_guardado
    tutorial.cerrar()
    dialogo.activo = False
    codice.activo = False
    transicion_capitulo = {"fase": "cierre", "indice": indice, "tiempo": 0.0}
    gestor.cambiar("transicion_capitulo")


def actualizar_transicion_capitulo(dt, adelantar=False):
    global transicion_capitulo, aviso_campana
    datos = transicion_capitulo
    if datos is None:
        gestor.cambiar("menu")
        return
    datos["tiempo"] += max(0.0, float(dt))
    duracion = (DURACION_CIERRE_CAPITULO if datos["fase"] == "cierre"
                else DURACION_INICIO_CAPITULO)
    if datos["tiempo"] < duracion and not (adelantar and datos["tiempo"] >= 0.8):
        return
    if datos["fase"] == "cierre":
        siguiente = datos["indice"] + 1
        if siguiente in gestor_capitulos.implementados:
            iniciar_capitulo(siguiente)
        else:
            transicion_capitulo = None
            gestor.cambiar("menu")
            if not aviso_campana:
                aviso_campana = "Has completado los capítulos disponibles. El siguiente está en desarrollo."
    else:
        indice = datos["indice"]
        transicion_capitulo = None
        _abrir_capitulo(indice)


def dibujar_transicion_capitulo():
    if transicion_capitulo is None:
        return
    datos = transicion_capitulo
    cierre = datos["fase"] == "cierre"
    indice = datos["indice"]
    romanos = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
    pantalla.fill((18, 21, 28))
    pygame.draw.line(pantalla, (130, 105, 64), (100, 160), (ANCHO-100, 160))
    pygame.draw.line(pantalla, (130, 105, 64), (100, 355), (ANCHO-100, 355))
    for y in (160, 355):
        pygame.draw.polygon(pantalla, DORADO, [
            (ANCHO//2,y-5),(ANCHO//2+5,y),(ANCHO//2,y+5),(ANCHO//2-5,y)
        ])
    titulo = ("EPÍLOGO" if indice == 7 else f"CAPÍTULO {romanos[indice]}") + (" COMPLETADO" if cierre else "")
    textos = [
        (titulo, "Georgia", 34, True, DORADO, 205),
        (gestor_capitulos.capitulos[indice], "Georgia", 26, False, BLANCO, 265),
    ]
    if cierre:
        siguiente = indice + 1
        pie = ("A continuación: " + gestor_capitulos.capitulos[siguiente]
               if siguiente in gestor_capitulos.implementados
               else "La campaña continuará en el próximo capítulo.")
        textos.append((pie, "Arial", 18, False, (180,180,185), 310))
    for texto, familia, tamano, negrita, color, y in textos:
        fuente_cartela = pygame.font.SysFont(familia, tamano, bold=negrita)
        imagen = fuente_cartela.render(texto, True, color)
        if imagen.get_width() > ANCHO-100:
            factor = (ANCHO-100)/imagen.get_width()
            imagen = pygame.transform.smoothscale(imagen, (
                ANCHO-100, max(1,round(imagen.get_height()*factor))
            ))
        pantalla.blit(imagen, imagen.get_rect(center=(ANCHO//2,y)))
    pie = pygame.font.SysFont("Arial", 15).render(
        "Continuando automáticamente · ENTER: adelantar · ESC: menú",
        True, (150,150,160)
    )
    pantalla.blit(pie, pie.get_rect(center=(ANCHO//2,ALTO-48)))
    duracion = DURACION_CIERRE_CAPITULO if cierre else DURACION_INICIO_CAPITULO
    opacidad = round(255 * max(0.0, 1-datos["tiempo"]/0.35,
                               1-(duracion-datos["tiempo"])/0.35))
    if opacidad > 0:
        velo = pygame.Surface((ANCHO,ALTO))
        velo.fill((18,21,28)); velo.set_alpha(min(255,opacidad))
        pantalla.blit(velo,(0,0))


# Menú principal y capítulos: botones con cursor y clic.
def dibujar_menu():
    menu_visual.dibujar(pantalla, aviso_campana or gestor_capitulos.aviso_guardado)


def dibujar_seleccion_capitulos():
    menu_visual.dibujar_capitulos(pantalla, gestor_capitulos, aviso_campana)

# Tutorial de exploracion
def mostrar_tutorial_exploracion():

    tutorial.mostrar(
        "CONTROLES DE EXPLORACIÓN",
        "Controlas a Eddard Stark",
        [
            ("A / D o flechas", "Desplazarse"),
            ("ESPACIO", "Saltar"),
            ("E", "Interactuar"),
            ("ENTER", "Avanzar diálogos"),
            ("TAB", "Abrir o cerrar el códice"),
            ("ESC", "Regresar")
        ],
        "Explora Harrenhal y habla con los personajes."
    )


# Tutorial de combate en las justas
def mostrar_tutorial_justas():

    tutorial.mostrar(
        "EL TORNEO DE HARRENHAL",
        "Controlas a Rhaegar Targaryen",
        [
            ("ESPACIO", "Iniciar la pasada"),
            ("Flechas arriba / abajo", "Apuntar la lanza"),
            ("ESPACIO", "Ejecutar el ataque"),
            ("R", "Continuar o repetir"),
            ("ESC", "Regresar al menú")
        ],
        "Un impacto perfecto derribará al adversario."
    )

# Bucle principal
ejecutando = True

while ejecutando:
    
    # Control de tiempo
    dt = reloj.tick(60) / 1000
    dt = min(dt, 0.05)
    audio.actualizar(lectura=dialogo.activo or codice.activo)

    # Códice global: accesible con TAB y pausa la escena sin alterar su estado.
    eventos_frame = []
    consultando_codice = codice.activo
    for evento in pygame.event.get():
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_F11:
            alternar_pantalla_completa()
            continue
        if evento.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
            datos = evento.dict.copy()
            datos["pos"] = posicion_logica(evento.pos)
            if evento.type == pygame.MOUSEMOTION:
                datos["rel"] = (
                    round(evento.rel[0] * ANCHO / area_presentacion.width),
                    round(evento.rel[1] * ALTO / area_presentacion.height)
                )
            evento = pygame.event.Event(evento.type, datos)
            if (pantalla_completa and evento.type == pygame.MOUSEBUTTONDOWN
                    and evento.button == 1 and boton_ventana.collidepoint(evento.pos)):
                alternar_pantalla_completa()
                continue
            if evento.pos == (-1, -1) and evento.type != pygame.MOUSEMOTION:
                continue
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif codice.activo:
            codice.manejar_evento(evento)
            consultando_codice = True
            if not codice.activo and gestor.es("codice_menu"):
                gestor.cambiar("menu")
        elif consultando_codice:
            # Evitar que clics o teclas del cierre lleguen al juego.
            continue
        elif (evento.type == pygame.KEYDOWN and evento.key == pygame.K_TAB
              and not gestor.es("menu") and not gestor.es("seleccion_capitulos")):
            codice.alternar()
            consultando_codice = True
        else:
            eventos_frame.append(evento)
    if not ejecutando:
        break
    if consultando_codice:
        if codice.activo:
            codice.dibujar(pantalla)
            presentar()
        continue

    if gestor.es("transicion_capitulo"):
        adelantar = False
        for evento in eventos_frame:
            if evento.type == pygame.QUIT:
                ejecutando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    transicion_capitulo = None
                    gestor.cambiar("menu")
                elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                    adelantar = True
        if not ejecutando:
            break
        if gestor.es("transicion_capitulo"):
            actualizar_transicion_capitulo(dt, adelantar)
        if gestor.es("transicion_capitulo"):
            dibujar_transicion_capitulo()
            presentar()
        continue


    # ===================================
    # SISTEMA DE TUTORIALES
    # ===================================
    if tutorial.activo:

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            elif evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_RETURN:
                    tutorial.cerrar()

        # Dibujar el escenario correspondiente
        if gestor.es("harrenhal"):

            escena_harrenhal.dibujar(
                pantalla,
                camara_x
            )

            escena_harrenhal.dibujar_interactuables(
                pantalla,
                camara_x
            )

        elif gestor.es("liza"):

            escena_liza.dibujar(pantalla)

        # Dibujar el tutorial sobre el escenario
        tutorial.dibujar(pantalla)

        presentar()
        continue
    
    #Menu principal
    if (
    gestor.es("menu")
    or gestor.es("codice_menu")
    or gestor.es("seleccion_capitulos")
    ):

        for evento in eventos_frame:
            if evento.type == pygame.QUIT:
                ejecutando = False
                break
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                if gestor.es("seleccion_capitulos"):
                    gestor.cambiar("menu")
                continue
            if evento.type != pygame.MOUSEBUTTONDOWN or evento.button != 1:
                continue
            if gestor.es("menu"):
                accion = menu_visual.accion_principal(evento.pos)
                if accion == "nueva":
                    if gestor_capitulos.reiniciar_campana():
                        aviso_campana = ""
                        iniciar_capitulo(0)
                    else:
                        aviso_campana = gestor_capitulos.aviso_guardado
                elif accion == "codice":
                    codice.activo = True
                    gestor.cambiar("codice_menu")
                elif accion == "salir":
                    ejecutando = False
                elif accion == "capitulos":
                    aviso_campana = ""
                    gestor.cambiar("seleccion_capitulos")
                elif accion == "continuar":
                    continuar = gestor_capitulos.capitulo_para_continuar()
                    if continuar is not None:
                        iniciar_capitulo(continuar)
                    else:
                        aviso_campana = "Has completado todos los capítulos implementados."
                if accion is not None:
                    menu_visual.restaurar_cursor()
                    break
            elif gestor.es("seleccion_capitulos"):
                accion = menu_visual.accion_capitulos(evento.pos, gestor_capitulos)
                if accion == "volver":
                    gestor.cambiar("menu")
                elif type(accion) is int:
                    iniciar_capitulo(accion)
                if accion is not None:
                    menu_visual.restaurar_cursor()
                    break

        # Dibujar la pantalla correspondiente
        if gestor.es("codice_menu"):
            pantalla.fill((25, 30, 38))
            codice.dibujar(pantalla)

        elif gestor.es("seleccion_capitulos"):
            dibujar_seleccion_capitulos()
            
        elif gestor.es("menu"):
            dibujar_menu()

        presentar()
        continue
    
    #Escena: Gran Banquete
    if gestor.es("banquete"):

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            elif evento.type == pygame.KEYDOWN:

                # No interrumpir la transición a las justas
                if escena_banquete.transicion_justas:
                    continue

                # Controlar el códice
                if evento.key == pygame.K_TAB:
                    if not dialogo.activo:
                        codice.alternar()
                    continue

                if codice.activo:
                    if evento.key == pygame.K_RIGHT:
                        codice.siguiente()
                    elif evento.key == pygame.K_LEFT:
                        codice.anterior()
                    continue

                # Avanzar conversaciones
                if dialogo.activo:
                    if evento.key == pygame.K_RETURN:
                        dialogo.avanzar()
                    continue
                
                
                # Regresar al exterior
                if evento.key == pygame.K_ESCAPE:
                    jugador.topleft = posicion_exterior
                    eddard.velocidad_y = 0
                    gestor.cambiar("harrenhal")
                    continue

                # Saltar
                if evento.key == pygame.K_SPACE:
                    eddard.saltar()

                # Interactuar
                if evento.key == pygame.K_e:

                    zona = jugador.inflate(80, 40)

                    # Hablar primero con Lyanna
                    if (
                        zona.colliderect(escena_banquete.lyanna)
                        and not escena_banquete.hablo_lyanna
                    ):

                        escena_banquete.hablo_lyanna = True

                        dialogo.iniciar([
                            (
                                "Lyanna Stark",
                                "Ned, este castillo es inmenso."
                            ),
                            (
                                "Eddard Stark",
                                "Nunca había visto tanta gente reunida."
                            ),
                            (
                                "Lyanna Stark",
                                "Espero que las justas sean interesantes."
                            )
                        ])

                    # Hablar con Robert después de Lyanna
                    elif (
                        zona.colliderect(escena_banquete.robert)
                        and escena_banquete.hablo_lyanna
                        and not escena_banquete.hablo_robert
                    ):

                        escena_banquete.hablo_robert = True

                        dialogo.iniciar([
                            (
                                "Robert Baratheon",
                                "¡Ned! Ven a disfrutar de las celebraciones."
                            ),
                            (
                                "Eddard Stark",
                                "Parece que ya conoces a medio Poniente."
                            ),
                            (
                                "Robert Baratheon",
                                "¡Y espero conocer a la otra mitad!"
                            )
                        ])
                        
                    # Escuchar a Rhaegar al final
                    elif (
                        zona.colliderect(escena_banquete.rhaegar)
                        and escena_banquete.hablo_lyanna
                        and escena_banquete.hablo_robert
                        and not escena_banquete.actuacion_rhaegar
                    ):

                        if objetivos_harrenhal.indice_actual < 2:

                            dialogo.iniciar([
                                (
                                    "Rhaegar Targaryen",
                                    "La celebración continuará dentro de poco."
                                )
                            ])

                        elif not escena_banquete.actuacion_rhaegar:

                            escena_banquete.actuacion_rhaegar = True

                            dialogo.iniciar([
                                (
                                    "Narrador",
                                    "El bullicio del gran salón comienza a apagarse."
                                ),
                                (
                                    "Narrador",
                                    "El príncipe Rhaegar toma su arpa y se dispone a cantar."
                                ),
                                (
                                    "Narrador",
                                    "Su interpretación llena el salón de una melancolía inesperada."
                                ),
                                (
                                    "Eddard Stark",
                                    "Pocas veces he visto tanta atención reunida en una sola persona."
                                ),
                                (
                                    "Narrador",
                                    "Entre los presentes, Lyanna Stark escucha profundamente conmovida."
                                ),
                                (
                                    "Narrador",
                                    "Al terminar la canción, algunas lágrimas recorren sus mejillas."
                                ),
                                (
                                    "Eddard Stark",
                                    "Lyanna intenta ocultar su emoción entre los demás invitados."
                                ),
                                (
                                    "Narrador",
                                    "La música termina, pero el recuerdo de aquella noche perdurará."
                                )
                            ])

                        else:

                            dialogo.iniciar([
                                (
                                    "Rhaegar Targaryen",
                                    "Que los días venideros sean dignos de recuerdo."
                                )
                            ])

        if not gestor.es("banquete"):
            continue
                        
        #Completar el objetivo del banquete
        if (
            escena_banquete.hablo_lyanna
            and escena_banquete.hablo_robert
            and objetivos_harrenhal.indice_actual == 1
        ):
            objetivos_harrenhal.avanzar()
            
            print(
                "Objetivo completado: Asistir al banquete."
            )

        # ===================================
        # TRANSICION AUTOMATICA A LAS JUSTAS
        # ===================================

        if not codice.activo:

            iniciar_justas = (
                escena_banquete.actualizar_transicion(
                    dt,
                    dialogo.activo
                )
            )

            if iniciar_justas:

                escena_liza.reiniciar()

                gestor.cambiar("liza")

                mostrar_tutorial_justas()

                continue

        # Actualizar al personaje
        teclas = pygame.key.get_pressed()

        bloqueado = (
            dialogo.activo
            or codice.activo
            or escena_banquete.transicion_justas
        )

        eddard.actualizar(
            dt,
            teclas,
            escena_banquete.suelo_colision,
            ANCHO,
            bloqueado=bloqueado
        )

        # Actualizar animación
        caminando = eddard.caminando
        en_suelo = eddard.en_suelo
        mirando_derecha = eddard.mirando_derecha

        if caminando and en_suelo:
            tiempo_animacion += dt

            if tiempo_animacion >= intervalo_animacion:
                tiempo_animacion -= intervalo_animacion
                frame_actual = (
                    frame_actual + 1
                ) % len(frames_walk)
        else:
            frame_actual = 0
            tiempo_animacion = 0

        # Dibujar el salón y sus personajes
        escena_banquete.dibujar(pantalla)

         # Seleccionar imagen según el movimiento vertical
        if not eddard.en_suelo:

            if eddard.velocidad_y < 0:
                imagen_actual = imagen_salto

            else:
                imagen_actual = imagen_caida

        elif caminando:
            imagen_actual = frames_walk[frame_actual]

        else:
            imagen_actual = imagen_idle

            
        # Cambiar orientación del personaje
        if not mirando_derecha:
            imagen_actual = pygame.transform.flip(
                imagen_actual,
                True,
                False
            )

        # Dibujar a Eddard sin cámara horizontal
        posicion_x = jugador.centerx - ANCHO_SPRITE // 2

        margen_inferior = round(
            (ALTO_LIENZO - 1530)
            * ALTO_IMAGEN / ALTO_LIENZO
        )

        posicion_y = (
            jugador.bottom
            - ALTO_SPRITE
            + margen_inferior
        )

        pantalla.blit(
            imagen_actual,
            (int(posicion_x), int(posicion_y))
        )

        # ===================================
        # HUD DEL GRAN BANQUETE
        # ===================================

        if (
            not dialogo.activo
            and not codice.activo
            and not escena_banquete.transicion_justas
        ):

            # Obtener el progreso narrativo
            paso = escena_banquete.obtener_paso_actual()

            objetivos = escena_banquete.obtener_objetivos()

            hud.dibujar_lista(
                pantalla,
                "El gran banquete de Harrenhal",
                objetivos,
                paso
            )

            # Obtener personaje del objetivo actual
            personaje = (
                escena_banquete.obtener_personaje_objetivo()
            )

            if personaje is not None:

                # Calcular la altura real de su sprite
                if paso == 0:

                    altura_sprite = (
                        escena_banquete.imagen_lyanna.get_height()
                    )

                    accion = "Hablar con Lyanna"

                elif paso == 1:

                    altura_sprite = (
                        escena_banquete.imagen_robert.get_height()
                    )

                    accion = "Hablar con Robert"

                else:

                    altura_sprite = (
                        escena_banquete.imagen_rhaegar.get_height()
                    )

                    accion = "Escuchar a Rhaegar"

                # Parte superior del personaje
                altura_cabeza = (
                    personaje.bottom - altura_sprite
                )

                # Marcador dorado
                hud.dibujar_marcador(
                    pantalla,
                    personaje.centerx,
                    altura_cabeza - 15
                )

                # Interacción contextual
                zona = jugador.inflate(80, 40)

                if zona.colliderect(personaje):

                    hud.dibujar_interaccion(
                        pantalla,
                        personaje.centerx,
                        altura_cabeza - 60,
                        accion
                    )

            # Ayuda discreta en la esquina superior derecha
            texto_regresar = hud.fuente_ayuda.render(
                "ESC - Exterior",
                True,
                hud.blanco
            )

            panel_regresar = hud.crear_panel(
                texto_regresar.get_width() + 24,
                30
            )

            panel_regresar.blit(
                texto_regresar,
                (12, 6)
            )

            pantalla.blit(
                panel_regresar,
                (
                    ANCHO - panel_regresar.get_width() - 16,
                    16
                )
            )

        # Dibujar interfaces
        dialogo.dibujar(pantalla)
        codice.dibujar(pantalla)

        # ===================================
        # FUNDIDO HACIA LAS JUSTAS
        # ===================================

        if escena_banquete.transicion_justas:

            progreso = min(
                1.0,
                escena_banquete.tiempo_transicion
                / escena_banquete.duracion_transicion
            )

            capa_negra = pygame.Surface(
                (ANCHO, ALTO)
            )

            capa_negra.fill((0, 0, 0))

            capa_negra.set_alpha(
                int(255 * progreso)
            )

            pantalla.blit(capa_negra, (0, 0))

            texto_transicion = fuente.render(
                "A la mañana siguiente...",
                True,
                DORADO
            )

            texto_transicion.set_alpha(
                int(255 * progreso)
            )

            pantalla.blit(
                texto_transicion,
                (
                    (
                        ANCHO
                        - texto_transicion.get_width()
                    ) // 2,

                    (
                        ALTO
                        - texto_transicion.get_height()
                    ) // 2
                )
            )

        presentar()
        continue
    

    # ===================================
    # ESCENA: JUSTAS JUGABLES CON RHAEGAR
    # ===================================
    if gestor.es("liza"):

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            elif (
                evento.type == pygame.KEYDOWN
                and evento.key in (pygame.K_F1, pygame.K_h)
            ):
                mostrar_tutorial_justas()
                break

            elif (
                evento.type == pygame.KEYDOWN
                and evento.key == pygame.K_ESCAPE
            ):
                if not escena_liza.torneo_completado:

                    gestor.cambiar("menu")

                    break

            else:
                escena_liza.manejar_evento(evento)

        if tutorial.activo:
            continue

        if gestor.es("liza"):

            escena_liza.actualizar(dt)

            # Rhaegar ha ganado el torneo completo
            if (
                escena_liza.torneo_completado
                and escena_liza.tiempo_transicion <= 0
            ):


                # Completar el objetivo de las justas
                if objetivos_harrenhal.indice_actual == 2:
                    objetivos_harrenhal.avanzar()

                # Comenzar la coronación de Lyanna
                escena_coronacion.reiniciar()
                gestor.cambiar("coronacion")
                escena_coronacion.dibujar(pantalla)

            else:
                escena_liza.dibujar(pantalla)

            presentar()


        continue
    
    # ===================================
    # ESCENA: CORONACION AUTOMATICA
    # ===================================
    if gestor.es("coronacion"):

        omitir_coronacion = False

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    omitir_coronacion = True

        if omitir_coronacion or escena_coronacion.actualizar(dt):

            # Completar el objetivo narrativo
            if objetivos_harrenhal.indice_actual == 3:
                objetivos_harrenhal.avanzar()

            completar_y_continuar(0)

        else:
            escena_coronacion.dibujar(pantalla)
            presentar()

        continue

    # ===================================
    # ESCENA: CAPITULO COMPLETADO
    # ===================================
    if gestor.es("capitulo_completado"):

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key in (
                    pygame.K_RETURN,
                    pygame.K_ESCAPE
                ):
                    gestor.cambiar("menu")
                    break

        if gestor.es("capitulo_completado"):

            pantalla.fill((25, 30, 38))

            fuente_final = pygame.font.SysFont(
                "Georgia", 38, bold=True
            )

            titulo_final = fuente_final.render(
                "CAPÍTULO 1 COMPLETADO",
                True,
                DORADO
            )

            subtitulo_final = fuente.render(
                "El Torneo de Harrenhal",
                True,
                BLANCO
            )

            ayuda_final = fuente.render(
                "ENTER o ESC - Volver al menú",
                True,
                BLANCO
            )

            pantalla.blit(
                titulo_final,
                (
                    (ANCHO - titulo_final.get_width()) // 2,
                    170
                )
            )

            pantalla.blit(
                subtitulo_final,
                (
                    (ANCHO - subtitulo_final.get_width()) // 2,
                    235
                )
            )

            pantalla.blit(
                ayuda_final,
                (
                    (ANCHO - ayuda_final.get_width()) // 2,
                    365
                )
            )

            presentar()

        continue

    # ===================================
    # CAPÍTULO 2: VADO DE CENIZA
    # ===================================
    if gestor.es("capitulo2"):

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            else:
                escena_capitulo2.manejar_evento(evento)

        if not ejecutando:
            break

        if escena_capitulo2.capitulo_completado:
            completar_y_continuar(1)
            continue

        if escena_capitulo2.solicita_salir:
            escena_capitulo2.solicita_salir = False
            gestor.cambiar("menu")
            continue

        escena_capitulo2.actualizar(dt)
        if escena_capitulo2.capitulo_completado:
            completar_y_continuar(1)
            continue
        escena_capitulo2.dibujar(pantalla)

        presentar()
        continue

        # ===================================
    # CAPÍTULO III: BATALLA DE LAS CAMPANAS
    # ===================================
    if gestor.es("capitulo3"):

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            else:
                escena_capitulo3.manejar_evento(evento)

        if not ejecutando:
            break

        if escena_capitulo3.terminada:
            completar_y_continuar(2)
            continue

        if escena_capitulo3.solicita_salir:
            escena_capitulo3.solicita_salir = False
            gestor.cambiar("menu")
            continue

        escena_capitulo3.actualizar(dt)
        if escena_capitulo3.terminada:
            completar_y_continuar(2)
            continue
        escena_capitulo3.dibujar(pantalla)

        presentar()
        continue
    
    if gestor.es("epilogo"):
        for evento in eventos_frame:
            if evento.type == pygame.QUIT:
                ejecutando = False
            else:
                escena_epilogo.manejar_evento(evento)
        if not ejecutando:
            break
        if escena_epilogo.solicita_salir:
            gestor.cambiar("menu")
            continue
        escena_epilogo.actualizar(dt)
        if escena_epilogo.terminada:
            gestor_capitulos.registrar_completado(7)
            aviso_campana = gestor_capitulos.aviso_guardado or "Has completado La Rebelión de Robert. Gracias por jugar."
            gestor.cambiar("menu")
            continue
        escena_epilogo.dibujar(pantalla)
        presentar()
        continue

    if gestor.es("capitulo7"):
        for evento in eventos_frame:
            if evento.type == pygame.QUIT:
                ejecutando = False
            else:
                escena_capitulo7.manejar_evento(evento)
        if not ejecutando:
            break
        if escena_capitulo7.solicita_salir:
            gestor.cambiar("menu")
            continue
        escena_capitulo7.actualizar(dt)
        if escena_capitulo7.terminada:
            completar_y_continuar(6)
            continue
        escena_capitulo7.dibujar(pantalla)
        presentar()
        continue

    if gestor.es("capitulo6"):
        for evento in eventos_frame:
            if evento.type == pygame.QUIT:
                ejecutando = False
            else:
                escena_capitulo6.manejar_evento(evento)
        if not ejecutando:
            break
        if escena_capitulo6.solicita_salir:
            gestor.cambiar("menu")
            continue
        escena_capitulo6.actualizar(dt)
        if escena_capitulo6.terminada:
            completar_y_continuar(5)
            continue
        escena_capitulo6.dibujar(pantalla)
        presentar()
        continue

    if gestor.es("capitulo5"):
        for evento in eventos_frame:
            if evento.type == pygame.QUIT:
                ejecutando = False
            else:
                escena_capitulo5.manejar_evento(evento)
        if not ejecutando:
            break
        if escena_capitulo5.solicita_salir:
            gestor.cambiar("menu")
            continue
        escena_capitulo5.actualizar(dt)
        if escena_capitulo5.terminada:
            completar_y_continuar(4)
            continue
        escena_capitulo5.dibujar(pantalla)
        presentar()
        continue

    if gestor.es("capitulo4"):

        for evento in eventos_frame:

            if evento.type == pygame.QUIT:
                ejecutando = False

            else:
                escena_capitulo4.manejar_evento(evento)

        if not ejecutando:
            break

        if escena_capitulo4.terminada:
            completar_y_continuar(3)
            continue

        if escena_capitulo4.solicita_salir:
            escena_capitulo4.solicita_salir = False
            gestor.cambiar("menu")
            continue

        escena_capitulo4.actualizar(dt)
        if escena_capitulo4.terminada:
            completar_y_continuar(3)
            continue
        escena_capitulo4.dibujar(pantalla)

        presentar()
        continue
    

    # Eventos
    for evento in eventos_frame:
        
        if evento.type == pygame.QUIT:
            ejecutando = False
            
        if evento.type == pygame.KEYDOWN:

            # Consultar los controles de exploracion
            if evento.key in (pygame.K_F1, pygame.K_h):
                if not dialogo.activo and not codice.activo:
                    mostrar_tutorial_exploracion()
                    break

            
            # Regresar al menú principal
            if evento.key == pygame.K_ESCAPE:

                if not dialogo.activo and not codice.activo:
                    gestor.cambiar("menu")

                continue
            
            # Abrir o cerrar el códice
            if evento.key == pygame.K_TAB:

                # No abrir el códice durante un diálogo
                if not dialogo.activo:
                    codice.alternar()

                continue

            # Navegar por el códice
            if codice.activo:

                if evento.key == pygame.K_RIGHT:
                    codice.siguiente()

                elif evento.key == pygame.K_LEFT:
                    codice.anterior()

                # No procesar otras teclas mientras está abierto
                continue
            
            # Si hay un diálogo abierto, ENTER permite avanzar
            if dialogo.activo:
                if evento.key == pygame.K_RETURN:
                    dialogo.avanzar()

                # No realizar otras acciones durante el diálogo
                continue
            
            # Saltar
            if evento.key == pygame.K_SPACE:
                eddard.saltar()
                
            # Interactuar
            if evento.key == pygame.K_e:

                zona = jugador.inflate(80, 40)

                
                # Hablar con Brandon Stark
                if zona.colliderect(brandon):

                    if objetivos_harrenhal.indice_actual == 0:

                        # Completar el segundo objetivo
                        objetivos_harrenhal.avanzar()

                        dialogo.iniciar([
                            (
                                "Brandon Stark",
                                "¡Ned! Al fin has llegado."
                            ),
                            (
                                "Eddard Stark",
                                "Harrenhal está lleno de visitantes."
                            ),
                            (
                                "Brandon Stark",
                                "Ven. Debemos reunirnos con los nuestros."
                            ),
                            (
                                "Brandon Stark",
                                "El banquete comenzará pronto."
                            )
                        ])

                    else:
                        dialogo.iniciar([
                            (
                                "Brandon Stark",
                                "Nos veremos durante las celebraciones."
                            )
                        ])

    if tutorial.activo:
        continue
                        
    #Actualizar a Ned
    teclas = pygame.key.get_pressed()
    
    #Bloquear controles durante dialogos o códice
    controles_bloqueados = dialogo.activo or codice.activo
    
    eddard.actualizar(
        dt,
        teclas,
        suelo,
        ANCHO_MUNDO,
        bloqueado=controles_bloqueados
    )

    # ===================================
    # SALIDA AUTOMATICA HACIA EL BANQUETE
    # ===================================

    avanzando_derecha = (
        teclas[pygame.K_d]
        or teclas[pygame.K_RIGHT]
    )

    if (
        gestor.es("harrenhal")
        and objetivos_harrenhal.indice_actual >= 1
        and not dialogo.activo
        and not codice.activo
        and avanzando_derecha
        and jugador.right >= ANCHO_MUNDO - 2
    ):

        # Guardar una posición segura para regresar
        posicion_exterior = (
            ANCHO_MUNDO - jugador.width - 100,
            suelo.top - jugador.height
        )

        # Colocar a Ned en la entrada del salón
        jugador.left = 25
        jugador.bottom = (
            escena_banquete.suelo_colision.top
        )

        eddard.velocidad_y = 0
        eddard.en_suelo = True

        frame_actual = 0
        tiempo_animacion = 0

        # Transición al gran banquete
        gestor.cambiar("banquete")

        continue
    
    #Compartir estados con el sistema de animación actual
    caminando = eddard.caminando
    en_suelo = eddard.en_suelo
    mirando_derecha = eddard.mirando_derecha

   
    #Actualizar animación
    if caminando and en_suelo:
        tiempo_animacion += dt
        
        if tiempo_animacion >= intervalo_animacion:
            tiempo_animacion -= intervalo_animacion
            
            frame_actual = (
                frame_actual + 1
            ) % len(frames_walk)
            
    else:
        frame_actual = 0
        tiempo_animacion = 0

        
    # Cámara que sigue al personaje
    camara_x = jugador.centerx - ANCHO // 2
    camara_x = max(0, min(camara_x, ANCHO_MUNDO - ANCHO))
    
    # Limpiar la pantalla antes de dibujar Harrenhal
    pantalla.fill((25, 30, 38))
    
    #Dibujar escenario de harrenhall
    escena_harrenhal.dibujar(
        pantalla,
        camara_x
    )
    
    #Dibujar interactuables de harrenhal
    escena_harrenhal.dibujar_interactuables(
        pantalla,
        camara_x
    )

    #Dibujar a Ned Stark
    
    # Seleccionar imagen según el movimiento vertical
    if not eddard.en_suelo:
        
        if eddard.velocidad_y < 0:
            imagen_actual = imagen_salto
            
        else:
            imagen_actual = imagen_caida
            
    elif caminando:
        imagen_actual = frames_walk[frame_actual]
        
    else:
        imagen_actual = imagen_idle
        
    #Cambiar la orientación si mira a la izquierda 
    if not mirando_derecha:
        imagen_actual = pygame.transform.flip(
            imagen_actual,
            True,
            False
        )
        
    #Centrar el sprite respecto al rectángulo del jugador
    posicion_x = (
        jugador.centerx
        - camara_x
        -ANCHO_SPRITE // 2
    )
    
    #Mantener pies sobre el suelo
    MARGEN_INFERIOR = round(
        (ALTO_LIENZO - 1530)
        * ALTO_IMAGEN / ALTO_LIENZO
    )
    
    posicion_y = (
        jugador.bottom
        - ALTO_SPRITE
        + MARGEN_INFERIOR
    )
    
    pantalla.blit(
        imagen_actual,
        (int(posicion_x), int(posicion_y))
    )
    
    # ===================================
    # HUD DEL EXTERIOR DE HARRENHAL
    # ===================================

    if not dialogo.activo and not codice.activo:

        if objetivos_harrenhal.indice_actual == 0:

            hud.dibujar_objetivo(
                pantalla,
                "Capítulo I - Harrenhal",
                "Encuentra a Brandon Stark",
                "Explora hacia la derecha"
            )

            # Posición de Brandon en pantalla
            brandon_x = brandon.centerx - camara_x

            brandon_y = (
                brandon.bottom
                - escena_harrenhal.imagen_brandon.get_height()
            )

            # Mostrar marcador si Brandon es visible
            if 10 < brandon_x < ANCHO - 10:

                hud.dibujar_marcador(
                    pantalla,
                    brandon_x,
                    brandon_y - 15
                )

        else:

            hud.dibujar_objetivo(
                pantalla,
                "Capítulo I - Harrenhal",
                "Asiste al gran banquete",
                "Continúa hacia la derecha"
            )

            # Flecha discreta hacia la salida
            pygame.draw.polygon(
                pantalla,
                (205, 173, 111),
                [
                    (ANCHO - 35, 220),
                    (ANCHO - 20, 230),
                    (ANCHO - 35, 240)
                ]
            )

        # Interacción contextual con Brandon
        zona = jugador.inflate(80, 40)

        if zona.colliderect(brandon):

            hud.dibujar_interaccion(
                pantalla,
                brandon.centerx - camara_x,
                brandon.bottom - 185,
                "Hablar con Brandon"
            )

    #Dibujar sistema de dialogos
    dialogo.dibujar(pantalla)
    
    #Dibujar codice
    codice.dibujar(pantalla)

    # Actualizar pantalla
    presentar()

# Cerrar Pygame
pygame.quit()
sys.exit()