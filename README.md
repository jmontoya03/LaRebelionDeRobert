# La Rebelión de Robert

## Canción de Sangre y Ceniza

Proyecto académico de Computación Gráfica de la Universidad Tecnológica de Pereira.
Aventura narrativa 2D en español, desarrollada con Python y Pygame: siete capítulos y un epílogo.

## Contenido

- `main.py`, `src/` y `assets/`: juego y recursos.
- `GDD_La_Rebelion_De_Robert.pdf`: documento de diseño.
- `Gameplay.mp4`: recorrido de referencia, almacenado mediante Git LFS.
- `.github/workflows/compilar-juego.yml`: compilación para Windows y Linux.

## Ejecutar el proyecto fuente

Con Python y Pygame disponibles, ejecutar `python main.py` desde la carpeta del proyecto.
La partida se genera localmente en `saves/progreso.json` y no se incluye en el repositorio.

## Construir ejecutables

Instalar las dependencias de `requirements-build.txt` y ejecutar `python build.py` en el sistema de destino. El resultado se guarda en `release/`. El flujo de GitHub Actions compila cada plataforma en su propio entorno.

Los paquetes finales incluyen ejecutable y recursos; no requieren instalar Python. Su publicación para jugadores se gestiona por separado. El GDD y el video son documentación del repositorio y no se incluyen como recursos necesarios para ejecutar el juego.

## Controles

A/D o flechas: desplazarse. E: interacción contextual. J/K/L: ataques y bloqueo en los capítulos correspondientes. ENTER/ESPACIO: avanzar la narración. TAB: códice. F11: pantalla completa o ventana. Los controles específicos se muestran dentro de cada capítulo.

Proyecto de aficionados inspirado en Canción de Hielo y Fuego, sin afiliación oficial.
