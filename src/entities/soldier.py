from src.entities.enemy import Enemy


class Soldier(Enemy):
    """
    Adaptador de compatibilidad para módulos antiguos.
    La representación visual procede de sprites; no dibuja figuras geométricas.
    """

    def __init__(
        self, x, suelo_y, faccion="realista",
        escala=1.0, decorativo=False
    ):
        super().__init__(
            x=x,
            suelo_y=suelo_y,
            nombre=f"Soldado {faccion.title()}",
            casa=faccion.title(),
            sprite_key="soldado_realista",
            vida=55,
            danio=10,
            velocidad=0 if decorativo else 95,
            alcance=105,
            enfriamiento=1.45,
            jefe=False
        )
        self.decorativo = bool(decorativo)

    def actualizar(self, dt, objetivo):
        if self.decorativo or self.muerto:
            if self.muerto:
                self.tiempo_muerte += dt
            return 0
        return super().actualizar(dt, objetivo)
