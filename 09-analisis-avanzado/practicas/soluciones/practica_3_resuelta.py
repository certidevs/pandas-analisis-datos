"""Práctica 3: Un índice con dos niveles

Módulo Análisis avanzado. Curso pandas para análisis de datos (CertiDevs).

Pon categoría y año como índice de filas y trabaja con él: pedir la cifra
de una categoría, pasar los años a columnas con `unstack` y volver a una tabla
plana con `reset_index`.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 09-analisis-avanzado/practicas/practica_3.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["anio"] = ventas["fecha"].dt.year


def indice(ventas):
    """Una copia de la tabla con `categoria` y `anio` como índice, ordenado"""
    return ventas.set_index(["categoria", "anio"]).sort_index()


def importe_categoria(indice, categoria):
    """El importe vendido de esa categoría en los dos años"""
    return round(float(indice.xs(categoria, level="categoria")["importe"].sum()), 2)


def cuadricula(indice):
    """La forma de la tabla que sale de sumar por categoría y año y pasar el año a columnas"""
    return indice["importe"].groupby(level=["categoria", "anio"]).sum().unstack("anio").shape


def columnas_planas(indice):
    """El número de columnas de la tabla plana que sale de `reset_index`"""
    return len(indice.reset_index().columns)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# el índice tiene dos niveles
assert list(indice(ventas).index.names) == ["categoria", "anio"]

# Calzado vende 106890,22 en los dos años
assert importe_categoria(indice(ventas), "Calzado") == 106890.22

# la cuadrícula tiene 6 filas y 2 columnas
assert cuadricula(indice(ventas)) == (6, 2)

# la tabla plana recupera las dos columnas del índice
assert columnas_planas(indice(ventas)) == 11
print("Práctica completa: todas las comprobaciones pasan.")
