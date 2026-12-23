"""Práctica 2: Elegir con loc, iloc y condiciones (solución)

Módulo Estructuras de datos. Curso pandas para análisis de datos (CertiDevs).

Elegir filas por posición con `iloc`, por condición con `loc`, y
combinar condiciones con `&`. Además, calcular una columna nueva
sobre la tabla entera.

Compruébala con:

    uv run python 02-estructuras/practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def tres_primeras(ventas):
    """Las tres primeras filas con producto e importe, como lista de tuplas."""
    filas = ventas.iloc[:3][["producto", "importe"]]
    return [(producto, round(float(importe), 2)) for producto, importe in filas.itertuples(index=False)]


def vendidos_en(ventas, ciudad, anio):
    """Cuántas filas hay de `ciudad` en el año `anio`."""
    mascara = (ventas["ciudad"] == ciudad) & (ventas["fecha"].dt.year == anio)
    return int(mascara.sum())


def tienda_grandes(ventas):
    """Una tupla con cuántas filas de la tienda superan los 100 € y su importe medio."""
    mascara = (ventas["canal"] == "Tienda") & (ventas["importe"] > 100)
    return (int(mascara.sum()), round(float(ventas.loc[mascara, "importe"].mean()), 2))


def importe_medio_neto(ventas):
    """El importe medio de `importe * (1 - descuento)`, con dos decimales."""
    return round(float((ventas["importe"] * (1 - ventas["descuento"])).mean()), 2)

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# las tres primeras filas
assert tres_primeras(ventas) == [('Bastones Veleta', 46.5), ('Mapa plegable Pirineos', 13.5), ('Batería solar Ruta', 69.0)]

# filas de Madrid en 2024
assert vendidos_en(ventas, "Madrid", 2024) == 1264

# filas de Madrid en 2025
assert vendidos_en(ventas, "Madrid", 2025) == 1579

# tienda con más de 100
assert tienda_grandes(ventas) == (407, 167.91)

# importe medio neto
assert round(float(importe_medio_neto(ventas)), 6) == 66.36

print("Práctica completa: todas las comprobaciones pasan.")
