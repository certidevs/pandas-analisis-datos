"""Práctica 2: Comparar periodos y medias móviles (solución)

Módulo Análisis avanzado. Curso pandas para análisis de datos (CertiDevs).

Comparar el mes con el anterior y los dos años, calcular una media
móvil de siete días y agrupar los clientes por el trimestre de su
primera compra.

Compruébala con:

    uv run python 09-analisis-avanzado/practicas/soluciones/practica_2_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

pedidos = pd.read_csv(DATOS / "pedidos.csv", parse_dates=["fecha"])
clientes = pd.read_csv(DATOS / "clientes.csv", parse_dates=["fecha_alta"])
lineas = pd.read_csv(DATOS / "lineas_pedido.csv")
productos = pd.read_csv(DATOS / "productos.csv")
opiniones = pd.read_csv(DATOS / "opiniones.csv")
ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def variacion_mensual(ventas):
    """Una tupla con cuántos meses vendieron menos que el anterior y la primera variación en porcentaje."""
    serie = ventas.set_index("fecha")["importe"].resample("MS").sum()
    variacion = serie.pct_change() * 100
    return (int((variacion < 0).sum()), round(float(variacion.dropna().iloc[0]), 2))


def media_movil_7(ventas):
    """La media móvil de siete días del importe diario el 15 de marzo de 2025, con dos decimales."""
    diario = ventas.set_index("fecha")["importe"].resample("D").sum()
    moviles = diario.rolling(7).mean()
    return round(float(moviles.loc[pd.Timestamp("2025-03-15")]), 2)


def comparar_anios(ventas):
    """Un diccionario con el total de 2024, el de 2025 y la variación porcentual entre los dos."""
    totales = ventas.groupby(ventas["fecha"].dt.year)["importe"].sum()
    total_2024 = float(totales.loc[2024])
    total_2025 = float(totales.loc[2025])
    return {
        "2024": round(total_2024, 2),
        "2025": round(total_2025, 2),
        "variacion": round(100 * (total_2025 - total_2024) / total_2024, 2),
    }


def primera_compra_por_trimestre(pedidos):
    """Un diccionario trimestre (como "2024-T1"): clientes cuya primera compra fue ese trimestre."""
    primeras = pedidos.groupby("cliente_id")["fecha"].min()
    trimestres = primeras.dt.year.astype(str) + "-T" + ((primeras.dt.month - 1) // 3 + 1).astype(str)
    return trimestres.value_counts().to_dict()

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
