"""Práctica 2: Tipos que ocupan menos

Módulo Rendimiento y buenas prácticas. Curso pandas para análisis de datos (CertiDevs).

Las columnas de texto repetido ocupan mucho más de lo necesario. Mide la
memoria de la tabla, conviértelas en categóricas y vuelve a medir: el ahorro se
ve en `memory_usage`. Y recuerda que leer solo las columnas que usan es más
barato que leerlo todo y tirar lo que sobra.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 08-rendimiento/practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def memoria(tabla):
    """Los bytes que ocupan la tabla, contando el contenido de las columnas de texto"""
    return int(tabla.memory_usage(deep=True).sum())


def optimizada(tabla):
    """Una copia de la tabla con `canal`, `categoria`, `ciudad` y `producto` como categóricas"""
    copia = tabla.copy()
    for columna in ["canal", "categoria", "ciudad", "producto"]:
        copia[columna] = copia[columna].astype("category")
    return copia


def ahorro(antes, despues):
    """El porcentaje de memoria ahorrada, como entero"""
    return int(round(100 * (1 - despues / antes)))


def solo_columnas(columnas):
    """El número de columnas que tiene la tabla al leer solo `columnas` del CSV"""
    return len(pd.read_csv(DATOS / "ventas.csv", usecols=list(columnas)).columns)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# la tabla original ocupa más que la de categóricas
optimizada_tabla = optimizada(ventas)
assert memoria(optimizada_tabla) < memoria(ventas)

# el ahorro supera el 30 %
assert ahorro(memoria(ventas), memoria(optimizada_tabla)) > 30

# y no llega al 100 %
assert ahorro(memoria(ventas), memoria(optimizada_tabla)) < 100

# leer tres columnas deja tres columnas
assert solo_columnas(["pedido_id", "fecha", "importe"]) == 3
print("Práctica completa: todas las comprobaciones pasan.")
