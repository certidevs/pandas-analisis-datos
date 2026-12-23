"""Práctica 1: Resumir por tiempo (solución)

Módulo Análisis avanzado. Curso pandas para análisis de datos (CertiDevs).

Resumir las ventas por mes, semana, día y año con `resample` y
encontrar el día con más venta.

Compruébala con:

    uv run python 09-analisis-avanzado/practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def ventas_por_mes(ventas):
    """Un diccionario "aaaa-mm": importe del mes con dos decimales."""
    serie = ventas.set_index("fecha")["importe"].resample("MS").sum()
    return {momento.strftime("%Y-%m"): round(float(total), 2) for momento, total in serie.items()}


def numero_semanas(ventas):
    """Cuántas semanas cubre `resample("W")`."""
    serie = ventas.set_index("fecha")["importe"].resample("W").sum()
    return len(serie)


def mejor_dia(ventas):
    """Una tupla con la fecha (texto) y el importe del día con más venta, con dos decimales."""
    serie = ventas.set_index("fecha")["importe"].resample("D").sum()
    momento = serie.idxmax()
    return (momento.strftime("%Y-%m-%d"), round(float(serie.max()), 2))


def ventas_por_anio(ventas):
    """Un diccionario año: importe total con dos decimales."""
    totales = ventas.groupby(ventas["fecha"].dt.year)["importe"].sum()
    return {int(anio): round(float(total), 2) for anio, total in totales.items()}

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# número de meses
assert len(ventas_por_mes(ventas)) == 24

# enero de 2024
assert round(float(ventas_por_mes(ventas)["2024-01"]), 6) == 28235.46

# diciembre de 2025
assert round(float(ventas_por_mes(ventas)["2025-12"]), 6) == 47347.33

# semanas
assert numero_semanas(ventas) == 105

# mejor día
assert mejor_dia(ventas) == ('2025-12-07', 3636.8)

# ventas por año
assert ventas_por_anio(ventas) == {2024: 398287.56, 2025: 468400.91}

print("Práctica completa: todas las comprobaciones pasan.")
