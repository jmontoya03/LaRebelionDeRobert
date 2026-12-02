import pygame


class CombatSystem:
    """Reglas compartidas de combate cuerpo a cuerpo."""

    VIDA_INICIAL = 100
    DANIO_NORMAL = 20
    DANIO_FUERTE = 35
    REDUCCION_BLOQUEO = 0.70

    @staticmethod
    def calcular_danio(danio, bloqueando=False, bloqueo_frontal=True):
        danio = max(0, int(danio))
        if bloqueando and bloqueo_frontal:
            return max(1, round(danio * (1 - CombatSystem.REDUCCION_BLOQUEO)))
        return danio

    @staticmethod
    def crear_hitbox(rect, direccion, ancho=145, alto=105, offset_y=22):
        if direccion >= 0:
            x = rect.right - 4
        else:
            x = rect.left - ancho + 4
        return pygame.Rect(x, rect.top + offset_y, ancho, alto)

    @staticmethod
    def aplicar_golpe(atacante, objetivo, hitbox, danio):
        if hitbox is None or objetivo.muerto:
            return False
        if not hitbox.colliderect(objetivo.rect):
            return False
        if atacante.ya_golpeo(objetivo.identificador):
            return False

        objetivo.recibir_danio(danio)
        atacante.registrar_golpe(objetivo.identificador)
        return True
