"""Práctica 2: Porcentajes, rankings y pivot (solución)

Módulo Agrupar y pivotar. Curso pandas para análisis de datos (CertiDevs).

Sacar el peso de cada canal sobre el total, el producto que más
vende de cada categoría y una tabla de categorías por canal con
`pivot_table`.

Compruébala con:

    uv run python 05-agrupar-y-pivotar/practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def peso_canal(ventas):
    """Un diccionario canal: porcentaje sobre el total con dos decimales."""
    totales = ventas.groupby("canal")["importe"].sum()
    porcentaje = 100 * totales / totales.sum()
    return {canal: round(float(p), 2) for canal, p in porcentaje.items()}


def top_producto(ventas):
    """Un diccionario categoría: producto con más importe vendido."""
    totales = ventas.groupby(["categoria", "producto"])["importe"].sum()
    ordenados = totales.reset_index().sort_values("importe", ascending=False)
    mejores = ordenados.groupby("categoria").first()
    return mejores["producto"].to_dict()


def pivot_canales(ventas):
    """Una tabla pivote categoría por canal con la suma del importe."""
    return ventas.pivot_table(index="categoria", columns="canal", values="importe", aggfunc="sum")


def filas_con_descuento(ventas):
    """Un diccionario canal: filas con descuento mayor que cero."""
    mascara = ventas["descuento"] > 0
    return ventas[mascara].groupby("canal").size().to_dict()

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# peso por canal
assert peso_canal(ventas) == {'App': 29.29, 'Tienda': 14.26, 'Web': 56.44}

# producto top por categoría
assert top_producto(ventas) == {'Acampada': 'Tienda Cabrales 4P', 'Accesorios': 'Bastones Veleta', 'Calzado': 'Botas Teide', 'Electrónica': 'Radiobaliza Alud', 'Mochilas': 'Mochila Peñalara 20 L', 'Ropa': 'Chaqueta Posets'}

# Ropa en Web
assert round(float(round(float(pivot_canales(ventas).loc["Ropa", "Web"]), 2)), 6) == 135076.8

# total del pivot
assert round(float(round(float(pivot_canales(ventas).to_numpy().sum()), 2)), 6) == 866688.47

# filas con descuento
assert filas_con_descuento(ventas) == {'App': 885, 'Tienda': 399, 'Web': 1629}

print("Práctica completa: todas las comprobaciones pasan.")
