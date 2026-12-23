"""Práctica 2: Mirar la tabla antes de confiar

Módulo Primeros pasos. Curso pandas para análisis de datos (CertiDevs).

Antes de resumir conviene mirar: cuántas filas y columnas tiene la
tabla, qué columnas son de texto, si hay filas repetidas y cuál es el importe
medio. Con `shape`, `dtypes`, `duplicated` y `mean` se ve en cuatro líneas.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-primeros-pasos/practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def dimensiones(ventas):
    """Una tupla con el número de filas y de columnas"""
    return (ventas.shape[0], ventas.shape[1])


def columnas_texto(ventas):
    """La lista de columnas de texto, en el orden de la tabla"""
    return [c for c in ventas.columns if isinstance(ventas[c].dtype, pd.StringDtype)]


def filas_repetidas(ventas):
    """El número de filas repetidas enteras"""
    return int(ventas.duplicated().sum())


def importe_medio(ventas):
    """El importe medio por fila, con dos decimales"""
    return round(float(ventas["importe"].mean()), 2)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# la tabla tiene 12638 filas y 10 columnas
assert dimensiones(ventas) == (12638, 10)

# cuatro columnas son de texto
assert columnas_texto(ventas) == ["ciudad", "canal", "categoria", "producto"]

# ninguna fila está repetida
assert filas_repetidas(ventas) == 0

# el importe medio es 68,58
assert importe_medio(ventas) == 68.58
print("Práctica completa: todas las comprobaciones pasan.")
