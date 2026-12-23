"""Práctica 1: Agrupar con groupby

Módulo Agrupar y pivotar. Curso pandas para análisis de datos (CertiDevs).

Resumir las ventas por canal y por categoría con `groupby`: sums,
medias y pedidos distintos, y sacar la categoría que más vende.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-agrupar-y-pivotar/practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def importe_por_canal(ventas):
    """Un diccionario canal: importe total con dos decimales."""
    raise NotImplementedError


def pedidos_por_categoria(ventas):
    """Un diccionario categoría: número de pedidos distintos."""
    raise NotImplementedError


def media_por_canal(ventas):
    """Un diccionario canal: importe medio por fila con dos decimales."""
    raise NotImplementedError


def categoria_top(ventas):
    """La categoría con más importe vendido."""
    raise NotImplementedError

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# importe por canal
assert importe_por_canal(ventas) == {'App': 253859.6, 'Tienda': 123631.32, 'Web': 489197.55}

# pedidos por categoría
assert pedidos_por_categoria(ventas) == {'Acampada': 1035, 'Accesorios': 3430, 'Calzado': 840, 'Electrónica': 896, 'Mochilas': 1748, 'Ropa': 2664}

# media por canal
assert media_por_canal(ventas) == {'App': 69.32, 'Tienda': 67.52, 'Web': 68.47}

# categoría que más vende
assert categoria_top(ventas) == 'Ropa'

print("Práctica completa: todas las comprobaciones pasan.")
