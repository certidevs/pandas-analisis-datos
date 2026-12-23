"""Práctica 2: Fechas, repetidas e imposibles (solución)

Módulo Limpieza. Curso pandas para análisis de datos (CertiDevs).

La exportación trae fechas en dos formatos, filas repetidas, huecos
en la ciudad y unidades imposibles. Cuéntalos antes de limpiar.

Compruébala con:

    uv run python 04-limpieza/practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

exportacion = pd.read_csv(DATOS / "exportacion_pedidos.csv", sep=";", encoding="utf-8-sig")


def fechas(exportacion):
    """Una tupla con cuántas fechas no se pueden leer y la fecha más reciente en texto."""
    fechas = pd.to_datetime(exportacion["Fecha "], format="mixed", dayfirst=True, errors="coerce")
    return (int(fechas.isna().sum()), fechas.max().strftime("%Y-%m-%d"))


def repetidas(exportacion):
    """Cuántas filas están repetidas enteras (la primera cuenta como original)."""
    return int(exportacion.duplicated().sum())


def imposibles(exportacion):
    """Cuántas filas traen unidades que faltan, son menores que 1 o mayores que 10."""
    uds = pd.to_numeric(exportacion["Uds."], errors="coerce")
    mascara = uds.isna() | (uds < 1) | (uds > 10)
    return int(mascara.sum())


def ciudad_faltante(exportacion):
    """Cuántas filas no traen ciudad."""
    return int(exportacion["Ciudad"].isna().sum())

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
