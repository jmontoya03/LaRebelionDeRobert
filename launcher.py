"""Punto de entrada del ejecutable portátil."""
import os
import sys
from pathlib import Path

raiz = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parent))
os.chdir(raiz)
import main  # noqa: E402,F401
