class SceneManager:

    def __init__(self):
        # Pantalla activa al iniciar
        self.escena_actual = "menu"

    def cambiar(self, nueva_escena):
        self.escena_actual = nueva_escena

    def es(self, nombre_escena):
        return self.escena_actual == nombre_escena