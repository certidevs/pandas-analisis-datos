"""Práctica 1: Columnas nuevas

Módulo Manipulación. Curso pandas para análisis de datos (CertiDevs).

La tabla no trae el precio de lista ni una etiqueta de importe alto, y
una columna estorba. Calcula una columna sobre la columna entera, renombra otra
y elimínala. Nada de bucles por filas: una operación sobre una columna se
aplica a todas las filas a la vez.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-manipulacion/practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["anio"] = ventas["fecha"].dt.year


def precio_de_lista(ventas):
    """El precio de lista total: unidades por precio, sin descuento"""
    return round(float((ventas["unidades"] * ventas["precio"]).sum()), 2)


def filas_de_100(ventas, umbral):
    """El número de filas con importe mayor o igual que `umbral`"""
    return int((ventas["importe"] >= umbral).sum())


def renombrar(ventas):
    """La lista de columnas con `importe` renombrada a `importe_eur` y sin `unidades`"""
    return list(ventas.rename(columns={"importe": "importe_eur"}).drop(columns=["unidades"]).columns)


def descuento_medio(ventas):
    """El descuento medio de la tabla, en porcentaje y con dos decimales"""
    return round(float(ventas["descuento"].mean() * 100), 2)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# el precio de lista suma 901590,30
assert precio_de_lista(ventas) == 901590.3

# hay 2821 filas de 100 euros o más
assert filas_de_100(ventas, 100) == 2821

# y 641 de 200 o más
assert filas_de_100(ventas, 200) == 641

# la columna renombrada se llama importe_eur y no queda unidades
columnas = renombrar(ventas)
assert columnas[:6] == ["pedido_id", "fecha", "ciudad", "canal", "categoria", "producto"]
assert "importe_eur" in columnas and "unidades" not in columnas

# el descuento medio es del 3,78 %
assert descuento_medio(ventas) == 3.78
print("Práctica completa: todas las comprobaciones pasan.")
