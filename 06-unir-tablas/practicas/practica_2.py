"""Práctica 2: Sin pareja y apilar

Módulo Unir tablas. Curso pandas para análisis de datos (CertiDevs).

Descubrir quién no tiene pareja con `indicator`, cuántos pedidos
tienen opinión y apilar los dos años con `concat`.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 06-unir-tablas/practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

pedidos = pd.read_csv(DATOS / "pedidos.csv", parse_dates=["fecha"])
clientes = pd.read_csv(DATOS / "clientes.csv", parse_dates=["fecha_alta"])
lineas = pd.read_csv(DATOS / "lineas_pedido.csv")
productos = pd.read_csv(DATOS / "productos.csv")
opiniones = pd.read_csv(DATOS / "opiniones.csv")
ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def clientes_sin_pedidos(clientes, pedidos):
    """Cuántos clientes no tienen ningún pedido."""
    raise NotImplementedError


def pedidos_con_opinion(pedidos, opiniones):
    """Cuántos pedidos distintos tienen al menos una opinión."""
    raise NotImplementedError


def reparto_indicator(clientes, pedidos):
    """Un diccionario con el reparto de `_merge` de la unión izquierda."""
    raise NotImplementedError


def apilar_anios(ventas):
    """Una tupla con las filas y el importe de apilar 2024 y 2025 por separado."""
    raise NotImplementedError

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# clientes sin pedidos
assert clientes_sin_pedidos(clientes, pedidos) == 317

# pedidos con opinión
assert pedidos_con_opinion(pedidos, opiniones) == 1441

# reparto del indicator
assert reparto_indicator(clientes, pedidos) == {'both': 6273, 'left_only': 317, 'right_only': 0}

# apilar los dos años
assert apilar_anios(ventas) == (12638, 866688.47)

print("Práctica completa: todas las comprobaciones pasan.")
