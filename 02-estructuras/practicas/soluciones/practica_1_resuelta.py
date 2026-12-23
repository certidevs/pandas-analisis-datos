"""Práctica 1: Conocer la tabla (solución)

Módulo Estructuras de datos. Curso pandas para análisis de datos (CertiDevs).

Carga las ventas de dos años y contéstale a la tabla: cuántas
filas y columnas tiene, cuánto vende cada canal, el gasto medio
por ciudad y el importe medio por unidad. Usa lo del módulo:
lectura con `parse_dates`, selección de columnas y condiciones.

Compruébala con:

    uv run python 02-estructuras/practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def resumen(ventas):
    """Una tupla con el número de filas y de columnas de la tabla."""
    return (ventas.shape[0], ventas.shape[1])


def importe_canal(ventas, canal):
    """El importe total vendido por `canal`, con dos decimales."""
    return round(float(ventas.loc[ventas["canal"] == canal, "importe"].sum()), 2)


def gasto_medio_ciudad(ventas, ciudad):
    """El importe medio de las filas de `ciudad`, con dos decimales."""
    return round(float(ventas.loc[ventas["ciudad"] == ciudad, "importe"].mean()), 2)


def importe_medio_por_unidad(ventas):
    """El importe medio dividido entre las unidades de cada fila, con dos decimales."""
    return round(float((ventas["importe"] / ventas["unidades"]).mean()), 2)

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# filas y columnas
assert resumen(ventas) == (12638, 10)

# total de Web
assert round(float(importe_canal(ventas, "Web")), 6) == 489197.55

# total de la tienda
assert round(float(importe_canal(ventas, "Tienda")), 6) == 123631.32

# media en Barcelona
assert round(float(gasto_medio_ciudad(ventas, "Barcelona")), 6) == 67.22

# media en Bilbao
assert round(float(gasto_medio_ciudad(ventas, "Bilbao")), 6) == 67.7

# importe medio por unidad
assert round(float(importe_medio_por_unidad(ventas)), 6) == 59.94

print("Práctica completa: todas las comprobaciones pasan.")
