from src.entities.enemy import Enemy


def _soldado(casa, nombre=None, x=720, vida=55, danio=10, velocidad=95):
    return {
        "x": x,
        "nombre": nombre or f"Soldado {casa}",
        "casa": casa,
        "sprite_key": "soldado_realista",
        "vida": vida,
        "danio": danio,
        "velocidad": velocidad,
        "alcance": 105,
        "enfriamiento": 1.45,
        "jefe": False,
    }


def _comandante(casa, x=900):
    return {
        "x": x,
        "nombre": f"Comandante {casa}",
        "casa": casa,
        "sprite_key": "soldado_realista",
        "vida": 100,
        "danio": 15,
        "velocidad": 82,
        "alcance": 115,
        "enfriamiento": 1.55,
        "jefe": True,
    }


PUERTO_GAVIOTA = [
    {
        "nombre": "Primera defensa",
        "enemigos": [
            _soldado("Realista", x=690),
            _soldado("Realista", x=850),
        ],
    },
    {
        "nombre": "Entrada de la fortaleza",
        "enemigos": [
            _soldado("Realista", x=820),
            _soldado("Realista", x=1010),
            _soldado("Realista", x=1200),
        ],
    },
    {
        "nombre": "Combate final: Marq Grafton",
        "enemigos": [
            {
                "x": 1000, "nombre": "Marq Grafton", "casa": "Grafton",
                "sprite_key": "marq_grafton", "vida": 170, "danio": 19,
                "velocidad": 78, "alcance": 125,
                "enfriamiento": 1.55, "jefe": True,
            }
        ],
    },
]

# El guion exige tres oleadas con soldados comunes y comandantes.
# La proporción 2 + 1 es una configuración inicial editable, no un dato del guion.
REFUGIO_ESTIVAL = [
    {
        "nombre": "Primera oleada: Casa Grandison",
        "enemigos": [
            _soldado("Grandison", x=700),
            _soldado("Grandison", x=870),
            _comandante("Grandison", x=1040),
        ],
    },
    {
        "nombre": "Segunda oleada: Casa Cafferen",
        "enemigos": [
            _soldado("Cafferen", x=760),
            _soldado("Cafferen", x=900),
            _soldado("Cafferen", x=1040),
            _comandante("Cafferen", x=1190),
        ],
    },
    {
        "nombre": "Tercera oleada: Casa Fell",
        "enemigos": [
            _soldado("Fell", x=830),
            _comandante("Fell", x=1030),
            {
                "x": 1210, "nombre": "Capitán Fell", "casa": "Fell",
                "sprite_key": "soldado_realista", "vida": 125, "danio": 18,
                "velocidad": 75, "alcance": 120,
                "enfriamiento": 1.65, "jefe": True,
            },
        ],
    },
]


class ArmyManager:
    """Administra etapas, enemigos, transiciones y conteo de una batalla."""

    def __init__(self, etapas, suelo_y, ancho_mundo):
        self.etapas = etapas
        self.suelo_y = int(suelo_y)
        self.ancho_mundo = int(ancho_mundo)
        self.indice_etapa = 0
        self.enemigos = []
        self.intermedio = False
        self.temporizador_intermedio = 0.0
        self.completado = False
        self._crear_etapa()

    def reiniciar(self):
        self.indice_etapa = 0
        self.enemigos = []
        self.intermedio = False
        self.temporizador_intermedio = 0.0
        self.completado = False
        self._crear_etapa()

    def _crear_etapa(self):
        if self.indice_etapa >= len(self.etapas):
            self.completado = True
            self.enemigos = []
            return

        self.enemigos = [
            Enemy(suelo_y=self.suelo_y, **datos)
            for datos in self.etapas[self.indice_etapa]["enemigos"]
        ]

    @property
    def nombre_etapa(self):
        if self.completado:
            return "Encuentro completado"
        return self.etapas[self.indice_etapa]["nombre"]

    @property
    def total_etapas(self):
        return len(self.etapas)

    @property
    def proxima_etapa(self):
        indice = self.indice_etapa + 1
        if indice < len(self.etapas):
            return self.etapas[indice]["nombre"]
        return "Encuentro completado"

    @property
    def enemigos_vivos(self):
        return sum(not enemigo.muerto for enemigo in self.enemigos)

    def actualizar(self, dt, jugador):
        if self.completado:
            return
        if self.intermedio:
            self.temporizador_intermedio -= dt
            if self.temporizador_intermedio <= 0:
                self.indice_etapa += 1
                self.intermedio = False
                self._crear_etapa()
            return

        for enemigo in list(self.enemigos):
            danio = enemigo.actualizar(dt, jugador.rect)
            if danio:
                jugador.recibir_danio(danio, enemigo.rect.centerx)

            if enemigo.muerto and enemigo.tiempo_muerte >= enemigo.duracion_muerte:
                self.enemigos.remove(enemigo)

        if not self.enemigos:
            if self.indice_etapa >= len(self.etapas) - 1:
                self.completado = True
            else:
                self.intermedio = True
                self.temporizador_intermedio = 1.8

    def aplicar_ataque_jugador(self, jugador):
        hitbox = jugador.obtener_hitbox_ataque()
        if hitbox is None:
            return

        for enemigo in self.enemigos:
            if enemigo.muerto:
                continue
            if hitbox.colliderect(enemigo.rect):
                if not jugador.ya_golpeo(enemigo.identificador):
                    enemigo.recibir_danio(jugador.danio_actual)
                    jugador.registrar_golpe(enemigo.identificador)

    def dibujar(self, pantalla, camara_x):
        for enemigo in self.enemigos:
            enemigo.dibujar(pantalla, camara_x)
