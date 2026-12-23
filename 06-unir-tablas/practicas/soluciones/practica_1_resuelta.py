"""Práctica 1: Unir con merge (solución)

Módulo Unir tablas. Curso pandas para análisis de datos (CertiDevs).

Unir `lineas` con `productos`, `pedidos` con `clientes` y comprobar
con `validate` que la unión es la que debe ser. Una venta es un
pedido entregado.

Compruébala con:

    uv run python 06-unir-tablas/practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

pedidos = pd.read_csv(DATOS / "pedidos.csv", parse_dates=["fecha"])
clientes = pd.read_csv(DATOS / "clientes.csv", parse_dates=["fecha_alta"])
lineas = pd.read_csv(DATOS / "lineas_pedido.csv")
productos = pd.read_csv(DATOS / "productos.csv")
opiniones = pd.read_csv(DATOS / "opiniones.csv")


def unir_lineas_productos(lineas, productos):
    """Una tupla con las filas de la unión y cuántas se quedan sin categoría."""
    unida = lineas.merge(productos, on="producto_id", how="left", validate="many_to_one")
    return (unida.shape[0], int(unida["categoria"].isna().sum()))


def pedidos_por_captacion(pedidos, clientes):
    """Un diccionario captación: número de pedidos."""
    unida = pedidos.merge(clientes, on="cliente_id", how="left")
    return unida.groupby("captacion").size().to_dict()


def entregados_top_ciudades(pedidos, clientes):
    """Las tres ciudades con más pedidos entregados, como lista de tuplas (ciudad, pedidos)."""
    unida = pedidos.merge(clientes, on="cliente_id", how="left")
    entregados = unida[unida["estado"] == "Entregado"]
    top = entregados.groupby("ciudad").size().sort_values(ascending=False).head(3)
    return [(str(ciudad), int(n)) for ciudad, n in top.items()]


def importe_lineas(lineas, productos):
    """La suma de `unidades * precio * (1 - descuento)` de todas las líneas, con dos decimales."""
    unida = lineas.merge(productos, on="producto_id", how="left")
    importe = unida["unidades"] * unida["precio_x"] * (1 - unida["descuento"])
    return round(float(importe.sum()), 2)

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# unión de líneas y productos
assert unir_lineas_productos(lineas, productos) == (13109, 0)

# pedidos por captación
assert pedidos_por_captacion(pedidos, clientes) == {'Boletín': 677, 'Buscador': 2703, 'Recomendación': 1123, 'Redes sociales': 1770}

# top ciudades
assert entregados_top_ciudades(pedidos, clientes) == [('Madrid', 1282), ('Barcelona', 1147), ('Valencia', 582)]

# importe de las líneas
assert round(float(importe_lineas(lineas, productos)), 6) == 900767.05

print("Práctica completa: todas las comprobaciones pasan.")
