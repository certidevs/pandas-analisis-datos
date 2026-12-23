"""Práctica 2: Filtrar, buscar y ordenar

Módulo Manipulación. Curso pandas para análisis de datos (CertiDevs).

Encuentra las filas que interesan y ordénalas: las ventas grandes por la
web, las dos ciudades que empiezan por B, los cinco productos que más venden y
el mismo filtro escrito con `query`.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-manipulacion/practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["anio"] = ventas["fecha"].dt.year


def filas_web_grandes(ventas, umbral):
    """El número de filas con importe mayor o igual que `umbral` y canal Web"""
    return int(((ventas["importe"] >= umbral) & (ventas["canal"] == "Web")).sum())


def ciudades_b(ventas):
    """La lista ordenada de ciudades que empiezan por B"""
    return sorted(c for c in ventas["ciudad"].unique() if c.startswith("B"))


def productos_top(ventas):
    """Los cinco productos con más importe vendido, de más a menos"""
    return ventas.groupby("producto")["importe"].sum().nlargest(5).index.tolist()


def web_con_query(ventas):
    """El número de filas de Web con importe mayor que 100, escrito con `query`"""
    return int(len(ventas.query("canal == 'Web' and importe > 100")))


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# hay 369 filas de Web de 200 euros o más
assert filas_web_grandes(ventas, 200) == 369

# las ciudades son Barcelona y Bilbao
assert ciudades_b(ventas) == ["Barcelona", "Bilbao"]

# la Chaqueta Posets encabeza la lista
assert productos_top(ventas)[0] == "Chaqueta Posets"

# la lista tiene cinco productos
assert len(productos_top(ventas)) == 5

# y 1567 filas pasan el filtro con query
assert web_con_query(ventas) == 1567
print("Práctica completa: todas las comprobaciones pasan.")
