"""Práctica 2: Comparar periodos y medias móviles

Módulo Análisis avanzado. Curso pandas para análisis de datos (CertiDevs).

Comparar el mes con el anterior y los dos años, calcular una media
móvil de siete días y agrupar los clientes por el trimestre de su
primera compra.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 09-analisis-avanzado/practicas/practica_2.py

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


def variacion_mensual(ventas):
    """Una tupla con cuántos meses vendieron menos que el anterior y la primera variación en porcentaje."""
    raise NotImplementedError


def media_movil_7(ventas):
    """La media móvil de siete días del importe diario el 15 de marzo de 2025, con dos decimales."""
    raise NotImplementedError


def comparar_anios(ventas):
    """Un diccionario con el total de 2024, el de 2025 y la variación porcentual entre los dos."""
    raise NotImplementedError


def primera_compra_por_trimestre(pedidos):
    """Un diccionario trimestre (como "2024-T1"): clientes cuya primera compra fue ese trimestre."""
    raise NotImplementedError

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# variación mensual
assert variacion_mensual(ventas) == (11, -12.05)

# media móvil del 15 de marzo
assert round(float(media_movil_7(ventas)), 6) == 754.35

# comparación de años
assert comparar_anios(ventas) == {'2024': 398287.56, '2025': 468400.91, 'variacion': 17.6}

# primeras compras del 2024-T1
assert primera_compra_por_trimestre(pedidos)["2024-T1"] == 225

# número de trimestres
assert len(primera_compra_por_trimestre(pedidos)) == 8

print("Práctica completa: todas las comprobaciones pasan.")
