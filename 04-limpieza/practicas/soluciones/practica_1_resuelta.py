"""Práctica 1: Números y textos (solución)

Módulo Limpieza. Curso pandas para análisis de datos (CertiDevs).

La exportación llega con `;` como separador, importes con coma
decimal y algunos con símbolo de euro, y ciudades con mayúsculas
que no cuadran. Convierte los importes en números y unifica las
ciudades antes de resumir.

Compruébala con:

    uv run python 04-limpieza/practicas/soluciones/practica_1_resuelta.py
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"

exportacion = pd.read_csv(DATOS / "exportacion_pedidos.csv", sep=";", encoding="utf-8-sig")


def dimensiones(exportacion):
    """Una tupla con el número de filas y de columnas."""
    return (exportacion.shape[0], exportacion.shape[1])


def importe_numerico(exportacion):
    """La suma de la columna de importes ya convertida en números, con dos decimales."""
    importes = pd.to_numeric(
        exportacion["Importe (EUR)"].astype(str)
        .str.replace(" €", "", regex=False)
        .str.replace(",", ".", regex=False),
    )
    return round(float(importes.sum()), 2)


def ciudades_limpias(exportacion):
    """Las ciudades sin mayúsculas de más y sin huecos, ordenadas alfabéticamente."""
    ciudades = exportacion["Ciudad"].dropna().astype(str).str.strip().str.lower()
    return sorted(ciudades.unique())


def filas_por_canal(exportacion):
    """Un diccionario canal: número de filas."""
    return exportacion["canal"].value_counts().to_dict()

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# filas y columnas
assert dimensiones(exportacion) == (1545, 10)

# suma de importes
assert round(float(importe_numerico(exportacion)), 6) == 107404.17

# ciudades limpias
assert ciudades_limpias(exportacion) == ['a coruña', 'barcelona', 'bilbao', 'granada', 'madrid', 'málaga', 'oviedo', 'sevilla', 'valencia', 'zaragoza']

# filas por canal
assert filas_por_canal(exportacion) == {'Web': 881, 'App': 443, 'Tienda': 221}

print("Práctica completa: todas las comprobaciones pasan.")
