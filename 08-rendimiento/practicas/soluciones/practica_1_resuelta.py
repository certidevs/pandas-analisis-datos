"""Práctica 1: Memoria y velocidad (solución)

Módulo Rendimiento y buenas prácticas. Curso pandas para análisis de datos (CertiDevs).

Operar sobre la columna entera en lugar de recorrer filas, medir
cuánta memoria ocupa cada versión y leer solo lo que hace falta.

Compruébala con:

    uv run python 08-rendimiento/practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")


def importe_subido(ventas):
    """La suma del importe de toda la tabla subido un 3 %, con dos decimales, operando sobre la columna entera."""
    return round(float((ventas["importe"] * 1.03).sum()), 2)


def memoria_antes_despues(ventas):
    """Una tupla con la memoria de la tabla antes y después de convertir las columnas de texto en `category`."""
    antes = int(ventas.memory_usage(deep=True).sum())
    compacta = ventas.copy()
    for columna in ["ciudad", "canal", "categoria", "producto"]:
        compacta[columna] = compacta[columna].astype("category")
    despues = int(compacta.memory_usage(deep=True).sum())
    return (antes, despues)


def lectura_liviana():
    """Una tupla con la forma y el tipo de `fecha` leyendo solo fecha e importe con `parse_dates`."""
    liviana = pd.read_csv(DATOS / "ventas.csv", usecols=["fecha", "importe"], parse_dates=["fecha"])
    return (liviana.shape, str(liviana["fecha"].dtype))

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# importe subido un 3 %
assert round(float(importe_subido(ventas)), 6) == 892689.12

# la versión compacta ocupa menos
assert memoria_antes_despues(ventas)[1] < memoria_antes_despues(ventas)[0]

# forma de la lectura liviana
assert lectura_liviana()[0] == (12638, 2)

# tipo de fecha
assert lectura_liviana()[1] == 'datetime64[us]'

print("Práctica completa: todas las comprobaciones pasan.")
