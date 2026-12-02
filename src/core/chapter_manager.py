"""Disponibilidad y progreso permanente de la campaña."""
import json
import os
import sys
from pathlib import Path

# True durante el desarrollo; False para jugar con los bloqueos de campaña.
MODO_DESARROLLO = False


class ChapterManager:
    def __init__(self, ruta_guardado=None, modo_desarrollo=None):
        self.capitulos = [
            "Torneo de Harrenhal", "El inicio de la rebelión",
            "La Batalla de las Campanas", "La Batalla del Tridente",
            "La Caída de Desembarco del Rey", "El Asedio de Bastión de Tormentas",
            "La Torre de la Alegría", "Un nuevo orden",
        ]
        self.implementados = (0, 1, 2, 3, 4, 5, 6, 7)
        self.modo_desarrollo = (MODO_DESARROLLO if modo_desarrollo is None
                                else bool(modo_desarrollo))
        self.ruta_guardado = Path(ruta_guardado) if ruta_guardado else (
            ((Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
              if sys.platform == "win32"
              else Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")))
             / "LaRebelionDeRobert" / "progreso.json")
            if getattr(sys, "frozen", False)
            else Path(__file__).resolve().parents[2] / "saves" / "progreso.json"
        )
        self.capitulo_actual = 0
        self.completados = set()
        self.aviso_guardado = ""
        self._cargar()

    @property
    def ultimo_desbloqueado(self):
        indice = 0
        while indice in self.completados and indice < len(self.capitulos) - 1:
            indice += 1
        return indice

    @property
    def capitulos_disponibles(self):
        return [i for i in self.implementados if self.esta_disponible(i)]

    def esta_disponible(self, indice):
        return (type(indice) is int and indice in self.implementados
                and (self.modo_desarrollo or indice <= self.ultimo_desbloqueado))

    def seleccionar(self, indice):
        if not self.esta_disponible(indice):
            return False
        self.capitulo_actual = indice
        return True

    def obtener_nombre(self):
        return self.capitulos[self.capitulo_actual]

    def estado_capitulo(self, indice):
        if indice not in self.implementados:
            return "Pendiente de desarrollo"
        if indice in self.completados:
            return "Completado"
        if indice <= self.ultimo_desbloqueado:
            return "Disponible"
        return "Pruebas" if self.modo_desarrollo else "Bloqueado"

    def reiniciar_campana(self):
        """Sustituir la partida anterior por una campaña sin capítulos completados."""
        anteriores = self.completados.copy()
        capitulo_anterior = self.capitulo_actual
        self.completados.clear()
        self.capitulo_actual = 0
        if self._guardar():
            return True
        # Si falla el guardado, conservar la partida anterior y avisar en el menú.
        self.completados = anteriores
        self.capitulo_actual = capitulo_anterior
        self.aviso_guardado = (
            "No se pudo reiniciar el guardado. La partida anterior se conserva."
        )
        return False

    def registrar_completado(self, indice):
        # Saltar a un capítulo bloqueado para probarlo no desbloquea la campaña.
        if (type(indice) is not int or indice not in self.implementados
                or indice > self.ultimo_desbloqueado):
            return False
        self.completados.add(indice)
        return self._guardar()

    def capitulo_para_continuar(self):
        indice = self.ultimo_desbloqueado
        return indice if indice in self.implementados and indice not in self.completados else None

    def _cargar(self):
        try:
            datos = json.loads(self.ruta_guardado.read_text(encoding="utf-8"))
            valores = datos.get("completados", [])
            if datos.get("version") != 1 or not isinstance(valores, list):
                raise ValueError("Formato de progreso no reconocido")
            validos = {i for i in valores if type(i) is int and 0 <= i < len(self.capitulos)}
            # Conservar únicamente la secuencia completada desde el capítulo 1.
            for i in range(len(self.capitulos)):
                if i not in validos:
                    break
                self.completados.add(i)
        except FileNotFoundError:
            pass
        except (OSError, ValueError, TypeError, AttributeError):
            self.aviso_guardado = "No se pudo leer el progreso. Se habilitó el capítulo 1."

    def _guardar(self):
        temporal = self.ruta_guardado.with_name(self.ruta_guardado.name + ".tmp")
        try:
            self.ruta_guardado.parent.mkdir(parents=True, exist_ok=True)
            temporal.write_text(json.dumps({
                "version": 1, "completados": sorted(self.completados)
            }, ensure_ascii=False, indent=2), encoding="utf-8")
            os.replace(temporal, self.ruta_guardado)
            self.aviso_guardado = ""
            return True
        except OSError:
            self.aviso_guardado = "El progreso sigue activo, pero no se pudo guardar en disco."
            return False
