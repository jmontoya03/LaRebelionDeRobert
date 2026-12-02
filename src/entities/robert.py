from src.entities.fighter import Fighter


class Robert(Fighter):
    """Configuración de Robert usando sus sprites de combate existentes."""

    BASE = "assets/characters/robert/combat/"

    def __init__(self, x, suelo_y, ancho_mundo):
        rutas = {
            "idle": [self.BASE + "idle_01.png"],
            "walk": [
                self.BASE + f"walk/walk_{i:02d}.png"
                for i in range(1, 9)
            ],
            # Los seis fotogramas de ataque se dividen en dos acciones.
            "attack_normal": [
                self.BASE + f"attack/attack_{i:02d}.png"
                for i in range(1, 4)
            ],
            "attack_heavy": [
                self.BASE + f"attack/attack_{i:02d}.png"
                for i in range(4, 7)
            ],
            "block": [
                self.BASE + f"block/block_{i:02d}.png"
                for i in range(1, 5)
            ],
            "hurt": [
                self.BASE + f"hurt/hurt_{i:02d}.png"
                for i in range(1, 4)
            ],
            "death": [
                self.BASE + f"death/death_{i:02d}.png"
                for i in range(1, 6)
            ],
            "victory": [
                self.BASE + f"victory/victory_{i:02d}.png"
                for i in range(1, 5)
            ],
            # Se conectarán los sprites de salto/caída si se incorporan.
            "jump": ["assets/characters/robert/combat/jump/jump_01.png"],
            "fall": ["assets/characters/robert/combat/fall/fall_01.png"],
        }

        super().__init__(
            x=x,
            suelo_y=suelo_y,
            ancho_mundo=ancho_mundo,
            animaciones=rutas,
            nombre="Robert Baratheon",
            tamano_sprite=(180, 240),
            vida=100,
            velocidad=245
        )
