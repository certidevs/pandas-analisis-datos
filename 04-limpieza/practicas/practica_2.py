"""Práctica 2: Fechas, repetidas e imposibles

Módulo Limpieza. Curso pandas para análisis de datos (CertiDevs).

La exportación trae fechas en dos formatos, filas repetidas, huecos
en la ciudad y unidades imposibles. Cuéntalos antes de limpiar.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-limpieza/practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

exportacion = pd.read_csv(DATOS / "exportacion_pedidos.csv", sep=";", encoding="utf-8-sig")


def fechas(exportacion):
    """Una tupla con cuántas fechas no se pueden leer y la fecha más reciente en texto."""
    raise NotImplementedError


def repetidas(exportacion):
    """Cuántas filas están repetidas enteras (la primera cuenta como original)."""
    raise NotImplementedError


def imposibles(exportacion):
    """Cuántas filas traen unidades que faltan, son menores que 1 o mayores que 10."""
    raise NotImplementedError


def ciudad_faltante(exportacion):
    """Cuántas filas no traen ciudad."""
    raise NotImplementedError

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# fechas
assert fechas(exportacion) == (0, '2025-12-31')

# filas repetidas
assert repetidas(exportacion) == 45

# unidades imposibles
assert imposibles(exportacion) == 4

# ciudades que faltan
assert ciudad_faltante(exportacion) == 62

print("Práctica completa: todas las comprobaciones pasan.")
