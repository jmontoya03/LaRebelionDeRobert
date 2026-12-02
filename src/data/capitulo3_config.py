
# ============================================================
# LA REBELION DE ROBERT
# CAPITULO III: LA BATALLA DE LAS CAMPANAS
# Configuracion narrativa y tecnica
# ============================================================

TITULO = "LA BATALLA DE LAS CAMPANAS"

SUBTITULO = "El ciervo sigue en pie"

ANCHO_MUNDO = 1920
SUELO_Y = 450

POSICION_INICIAL_ROBERT = 150

# ============================================================
# RECURSOS EXISTENTES
# ============================================================

FONDOS = {
    "calles": "assets/backgrounds/capitulo_03/calles_septo.png",
    "plaza": "assets/backgrounds/capitulo_03/plaza_campanas.png",
    "exterior": (
        "assets/backgrounds/capitulo_02/"
        "septo_de_piedra.png"
    ),
}

# Los escenarios interiores quedan pendientes de sprites.
# No se reutilizara el fondo exterior como si fuera una calle.

# ============================================================
# ESCENA 1: UN REFUGIO ENTRE LAS SOMBRAS
# ============================================================

ESCENA_1 = [
    (
        "Soldado rebelde",
        "Mi señor, no podemos continuar mucho más. "
        "Los hombres están exhaustos."
    ),
    (
        "Robert Baratheon",
        "Entonces descansaremos aquí. No pienso entregarles "
        "esta ciudad a los hombres del rey."
    ),
    (
        "Habitante",
        "Lord Baratheon, las patrullas realistas han sido "
        "vistas en los caminos."
    ),
    (
        "Robert Baratheon",
        "Que vengan. No será la primera vez que tengo "
        "que enfrentarme a un ejército."
    ),
    (
        "Narrador",
        "La derrota había obligado a Robert a retirarse, "
        "pero la rebelión todavía respiraba."
    ),
]

# ============================================================
# ESCENA 2: EL CIERVO ESCONDIDO
# ============================================================

DIALOGOS_EXPLORACION = [
    (
        "Habitante",
        "¡Por los Siete! ¿Eres tú, lord Robert?"
    ),
    (
        "Robert Baratheon",
        "Mantén la voz baja. No necesito que media ciudad "
        "conozca mi ubicación."
    ),
    (
        "Habitante",
        "Los hombres del rey están registrando las casas."
    ),
    (
        "Robert Baratheon",
        "Entonces será mejor que encuentres una puerta "
        "que no conozcan."
    ),
]

DIALOGO_PATRULLA = [
    (
        "Soldado realista",
        "¡Ahí está! ¡El ciervo! ¡No dejéis que escape!"
    ),
    (
        "Robert Baratheon",
        "Parece que mi descanso tendrá que esperar."
    ),
]

OBJETIVOS_EXPLORACION = [
    "Habla con los habitantes.",
    "Derrota a la patrulla realista.",
    "Alcanza la vivienda segura.",
]

# ============================================================
# PATRULLA DE LA ESCENA 2
# ============================================================

PATRULLA_ESCONDITE = [
    {
        "x": 850,
        "nombre": "Soldado realista",
        "casa": "Corona",
        "sprite_key": "soldado_realista",
        "vida": 55,
        "danio": 10,
        "velocidad": 95,
        "alcance": 105,
        "enfriamiento": 1.45,
        "jefe": False,
    },
    {
        "x": 1010,
        "nombre": "Soldado realista",
        "casa": "Corona",
        "sprite_key": "soldado_realista",
        "vida": 55,
        "danio": 10,
        "velocidad": 95,
        "alcance": 105,
        "enfriamiento": 1.45,
        "jefe": False,
    },
]

# ============================================================
# ESCENA 3: LA BUSQUEDA DEL REBELDE
# ============================================================

ESCENA_3 = [
    (
        "Capitán realista",
        "Mi señor, nuestros exploradores aseguran que "
        "Robert Baratheon se encuentra dentro de la ciudad."
    ),
    (
        "Jon Connington",
        "Entonces no abandonaremos estas calles hasta encontrarlo."
    ),
    (
        "Capitán realista",
        "¿Y si los habitantes se niegan a cooperar?"
    ),
    (
        "Jon Connington",
        "Recordadles quién gobierna los Siete Reinos."
    ),
    (
        "Narrador",
        "Jon Connington sabía que capturar a Robert "
        "podía poner fin a la rebelión."
    ),
]

# ============================================================
# ESCENA 4: LAS CAMPANAS ANUNCIAN LA GUERRA
# ============================================================

DIALOGOS_CAMPANAS = [
    (
        "Robert Baratheon",
        "¿Qué significa ese sonido?"
    ),
    (
        "Habitante",
        "Las campanas, mi señor. Alguien ha dado la alarma."
    ),
    (
        "Robert Baratheon",
        "Entonces nuestros enemigos ya saben que alguien se acerca."
    ),
    (
        "Habitante",
        "¿Son nuestros hombres?"
    ),
    (
        "Robert Baratheon",
        "Espero que sí. Porque pronto tendremos muchos problemas."
    ),
]

PATRULLA_CAMPANAS = [
    {
        "x": 850,
        "nombre": "Soldado realista",
        "casa": "Corona",
        "sprite_key": "soldado_realista",
        "vida": 60,
        "danio": 11,
        "velocidad": 100,
        "alcance": 110,
        "enfriamiento": 1.4,
        "jefe": False,
    },
    {
        "x": 1040,
        "nombre": "Soldado realista",
        "casa": "Corona",
        "sprite_key": "soldado_realista",
        "vida": 60,
        "danio": 11,
        "velocidad": 100,
        "alcance": 110,
        "enfriamiento": 1.4,
        "jefe": False,
    },
]

# ============================================================
# ESCENA 5: LOS LOBOS Y EL PEZ
# ============================================================

ESCENA_5 = [
    (
        "Robert Baratheon",
        "¡Ned!"
    ),
    (
        "Eddard Stark",
        "Pensé que tendríamos que buscarte por todas "
        "las Tierras de los Ríos."
    ),
    (
        "Robert Baratheon",
        "No iba a permitir que os llevarais toda la diversión."
    ),
    (
        "Hoster Tully",
        "Lord Robert, mis hombres han recorrido un largo camino. "
        "Espero que esta ciudad valga el esfuerzo."
    ),
    (
        "Robert Baratheon",
        "Lord Hoster, os aseguro que no olvidaréis esta jornada."
    ),
    (
        "Hoster Tully",
        "La Corona ha llevado su guerra a mis tierras. "
        "No permitiré que siga haciéndolo sin oposición."
    ),
    (
        "Eddard Stark",
        "Connington tiene la ciudad rodeada. Debemos actuar "
        "antes de que pueda reorganizar sus fuerzas."
    ),
    (
        "Robert Baratheon",
        "Entonces terminemos con esto."
    ),
]

# ============================================================
# ESCENA 6: LA BATALLA DE LAS CALLES
# ============================================================

def soldado(
    nombre,
    x,
    vida=60,
    danio=11,
    velocidad=100,
):
    return {
        "x": x,
        "nombre": nombre,
        "casa": "Realistas",
        "sprite_key": "soldado_realista",
        "vida": vida,
        "danio": danio,
        "velocidad": velocidad,
        "alcance": 110,
        "enfriamiento": 1.45,
        "jefe": False,
    }


def comandante(nombre, x):
    return {
        "x": x,
        "nombre": nombre,
        "casa": "Realistas",
        "sprite_key": "soldado_realista",
        "vida": 105,
        "danio": 16,
        "velocidad": 82,
        "alcance": 120,
        "enfriamiento": 1.65,
        "jefe": True,
    }


OLEADAS_BATALLA = [
    {
        "nombre": "Primera oleada: Infantería realista",
        "enemigos": [
            soldado("Infante realista", 850),
            soldado("Infante realista", 1030),
            soldado("Guardia realista", 1210),
        ],
    },
    {
        "nombre": "Segunda oleada: Guardia de Connington",
        "enemigos": [
            soldado("Guardia realista", 850, 75, 13),
            soldado("Guardia realista", 1030, 75, 13),
            soldado("Guardia realista", 1210, 75, 13),
            comandante("Comandante realista", 1390),
        ],
    },
    {
        "nombre": "Tercera oleada: Defensa de la plaza",
        "enemigos": [
            soldado("Defensor realista", 850, 80, 14),
            soldado("Defensor realista", 1030, 80, 14),
            comandante("Oficial realista", 1210),
        ],
    },
]

DIALOGOS_COMBATE = [
    (
        "Eddard Stark",
        "¡Robert, por aquí! ¡No dejéis que alcancen la plaza!"
    ),
    (
        "Hoster Tully",
        "¡Hombres de los Ríos, mantened la formación!"
    ),
    (
        "Robert Baratheon",
        "¡Que vengan todos! ¡Hoy no abandonaremos esta ciudad!"
    ),
]

# ============================================================
# ESCENA 7: EL COMANDANTE DE LA CORONA
# ============================================================

DIALOGOS_CONNINGTON = [
    (
        "Jon Connington",
        "¡Retirada! ¡Reagrupad las tropas!"
    ),
    (
        "Robert Baratheon",
        "¡Connington! ¡No encontraréis refugio detrás de vuestros soldados!"
    ),
    (
        "Jon Connington",
        "Esta batalla no termina aquí, Baratheon."
    ),
    (
        "Robert Baratheon",
        "Para hoy, es suficiente."
    ),
]

JEFE_FINAL = {
    "x": 1050,
    "nombre": "Capitán de la guardia realista",
    "casa": "Corona",
    "sprite_key": "capitan_realista",
    "vida": 190,
    "danio": 22,
    "velocidad": 78,
    "alcance": 135,
    "enfriamiento": 1.8,
    "jefe": True,
}

# ============================================================
# ESCENA 8: EL PRECIO DE LAS CAMPANAS
# ============================================================

ESCENA_8 = [
    (
        "Eddard Stark",
        "Lo conseguimos. Connington ha tenido que retirarse."
    ),
    (
        "Robert Baratheon",
        "No hemos terminado con él. Ni con el rey."
    ),
    (
        "Hoster Tully",
        "Habéis conseguido algo más importante que una victoria. "
        "Habéis demostrado que la Corona puede ser derrotada "
        "incluso en sus propias campañas."
    ),
    (
        "Robert Baratheon",
        "Y mientras siga en pie, no dejaré de luchar."
    ),
    (
        "Eddard Stark",
        "La rebelión se extenderá. Pronto todo Poniente tendrá "
        "que decidir de qué lado está."
    ),
    (
        "Narrador",
        "Las campanas de Septo de Piedra anunciaron la derrota "
        "de las fuerzas reales. Robert Baratheon había sobrevivido. "
        "La rebelión había encontrado nuevos aliados."
    ),
]

# ============================================================
# TUTORIALES
# ============================================================

TUTORIALES = {
    "exploracion": {
        "titulo": "CONTROLES · SEPTO DE PIEDRA",
        "subtitulo": "Explora la ciudad y encuentra refugio.",
        "lineas": [
            "A / D o FLECHAS: caminar.",
            "ESPACIO: saltar.",
            "E: interactuar con habitantes.",
            "J: ataque normal.",
            "K: ataque fuerte.",
            "L: bloquear.",
            "F1 / H: consultar la ayuda.",
        ],
    },

    "campanas": {
        "titulo": "CONTROLES · LAS CAMPANAS",
        "subtitulo": "Alcanza la plaza y derrota las patrullas.",
        "lineas": [
            "Avanza por las calles hasta la plaza.",
            "Derrota a los soldados que bloquean el camino.",
            "Utiliza el bloqueo para reducir el daño frontal.",
            "Espera la llegada de los aliados.",
        ],
    },

    "batalla": {
        "titulo": "CONTROLES · BATALLA DE LAS CALLES",
        "subtitulo": "Combate junto a las fuerzas rebeldes.",
        "lineas": [
            "Derrota las tres oleadas realistas.",
            "Eddard te apoyará durante el combate.",
            "Hoster dirigirá las fuerzas de los Ríos.",
            "J: ataque normal. K: ataque fuerte.",
            "L: bloquear. ESPACIO: saltar.",
        ],
    },

    "jefe": {
        "titulo": "CONTROLES · CAPITAN REALISTA",
        "subtitulo": "Elimina al capitán de la guardia.",
        "lineas": [
            "Observa sus movimientos antes de atacar.",
            "Evita sus ataques fuertes.",
            "Bloquea y aprovecha sus tiempos de recuperación.",
            "Derrota al capitán para despejar la plaza.",
        ],
    },
}

# ============================================================
# CONTROLES GENERALES
# ============================================================

CONTROLES = [
    ("A / D", "Movimiento"),
    ("FLECHAS", "Movimiento"),
    ("ESPACIO", "Saltar"),
    ("J", "Ataque normal"),
    ("K", "Ataque fuerte"),
    ("L", "Bloquear"),
    ("E", "Interactuar"),
    ("F1 / H", "Controles y ayuda"),
    ("ESC", "Salir al menú"),
]

# ============================================================
# SECTORES DEL NIVEL
# ============================================================

SECTORES = {
    "entrada": {
        "inicio": 0,
        "final": 450,
        "nombre": "Entrada de la ciudad",
    },

    "calles": {
        "inicio": 450,
        "final": 1050,
        "nombre": "Calles interiores",
    },

    "plaza": {
        "inicio": 1050,
        "final": 1650,
        "nombre": "Plaza de las Campanas",
    },

    "mando": {
        "inicio": 1650,
        "final": 2200,
        "nombre": "Sector de mando realista",
    },
}
