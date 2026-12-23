"""Práctica 1: Agrupar con groupby (solución)

Módulo Agrupar y pivotar. Curso pandas para análisis de datos (CertiDevs).

Resumir las ventas por canal y por categoría con `groupby`: sums,
medias y pedidos distintos, y sacar la categoría que más vende.

Compruébala con:

    uv run python 05-agrupar-y-pivotar/practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def importe_por_canal(ventas):
    """Un diccionario canal: importe total con dos decimales."""
    totales = ventas.groupby("canal")["importe"].sum()
    return {canal: round(float(total), 2) for canal, total in totales.items()}


def pedidos_por_categoria(ventas):
    """Un diccionario categoría: número de pedidos distintos."""
    pedidos = ventas.groupby("categoria")["pedido_id"].nunique()
    return {categoria: int(total) for categoria, total in pedidos.items()}


def media_por_canal(ventas):
    """Un diccionario canal: importe medio por fila con dos decimales."""
    medias = ventas.groupby("canal")["importe"].mean()
    return {canal: round(float(media), 2) for canal, media in medias.items()}


def categoria_top(ventas):
    """La categoría con más importe vendido."""
    totales = ventas.groupby("categoria")["importe"].sum()
    return str(totales.idxmax())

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
