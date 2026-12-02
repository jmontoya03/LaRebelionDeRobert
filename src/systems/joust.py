class JoustSystem:

    def __init__(self):

        # Estado del enfrentamiento
        self.activo = False
        self.resultado = None

        # Progreso del torneo
        self.rival_actual = 0

        self.rivales = [
            "Yohn Royce",
            "Arthur Dayne",
            "Barristan Selmy"
        ]

        # Estadísticas de las justas
        self.puntos_jugador = 0
        self.puntos_rival = 0

        # Estado de la pasada
        self.pasada_actual = 0
        self.max_pasadas = 3

    def iniciar_combate(self):

        self.activo = True
        self.resultado = None
        self.puntos_jugador = 0
        self.puntos_rival = 0
        self.pasada_actual = 0

    def registrar_pasada(self, puntos_jugador, puntos_rival):

        if not self.activo:
            return

        self.puntos_jugador += puntos_jugador
        self.puntos_rival += puntos_rival

        self.pasada_actual += 1

        if self.pasada_actual >= self.max_pasadas:
            self.finalizar_combate()

    def finalizar_combate(self):

        self.activo = False

        if self.puntos_jugador > self.puntos_rival:
            self.resultado = "victoria"

        elif self.puntos_jugador < self.puntos_rival:
            self.resultado = "derrota"

        else:
            self.resultado = "empate"

    def siguiente_rival(self):

        if self.resultado != "victoria":
            return False

        self.rival_actual += 1

        return self.rival_actual >= len(self.rivales)

    def reiniciar(self):

        self.activo = False
        self.resultado = None
        self.rival_actual = 0
        self.puntos_jugador = 0
        self.puntos_rival = 0
        self.pasada_actual = 0
