"""Práctica 1: El resumen de la directora

Módulo Primeros pasos. Curso pandas para análisis de datos (CertiDevs).

La directora quiere un resumen de dos años en cuatro números: cuánto
vende cada categoría, qué año vende más, cuántas filas del canal App hay en
2025 y si los grupos suman el total. Usa lo del módulo: leer el CSV, agrupar
con `groupby` y sumar una columna.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-primeros-pasos/practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["anio"] = ventas["fecha"].dt.year


def importe_categoria(ventas, categoria):
    """El importe total vendido de `categoria`, con dos decimales"""
    return round(float(ventas.loc[ventas["categoria"] == categoria, "importe"].sum()), 2)


def mejor_anio(ventas):
    """El año con más importe vendido"""
    return int(ventas.groupby("anio")["importe"].sum().idxmax())


def filas_app_2025(ventas):
    """El número de filas del canal App de 2025"""
    return int(len(ventas[(ventas["canal"] == "App") & (ventas["anio"] == 2025)]))


def cuadran(ventas):
    """True si la suma de las categorías es el total de la tabla"""
    grupos = ventas.groupby("categoria")["importe"].sum().sum()
    return bool(abs(float(grupos - ventas["importe"].sum())) < 0.01)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# Ropa es la categoría que más vende
assert importe_categoria(ventas, "Ropa") == 241197.32

# y Accesorios la segunda
assert importe_categoria(ventas, "Accesorios") == 140158.84

# el año con más ventas es 2025
assert mejor_anio(ventas) == 2025

# el canal App tiene 2007 filas en 2025
assert filas_app_2025(ventas) == 2007

# los grupos cuadran con el total
assert cuadran(ventas) is True
print("Práctica completa: todas las comprobaciones pasan.")
