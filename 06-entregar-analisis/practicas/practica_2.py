"""Práctica 2: Entregar en Excel

Módulo Entregar el análisis. Curso pandas para análisis de datos (CertiDevs).

Escribe un libro con una hoja por tabla, léelo de vuelta y comprueba
que los totales cuadran. El libro se escribe en un fichero temporal,
así que la práctica no deja ficheros en el repositorio.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

import tempfile

_tmp = tempfile.TemporaryDirectory()
RUTA = Path(_tmp.name) / "informe.xlsx"


def escribir_informe(ventas, ruta):
    """Escribe en `ruta` una hoja "Canales" con el importe por canal y una hoja "Categorías" con el importe por categoría."""
    raise NotImplementedError


def totales_hojas(ruta):
    """Un diccionario hoja: suma de su columna de importes con dos decimales."""
    raise NotImplementedError


def hoja_notas(ventas, ruta):
    """Añade a `ruta` una hoja "Notas" con dos filas (concepto y valor) y devuelve su contenido como lista de tuplas."""
    raise NotImplementedError

# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# escribir el informe
assert escribir_informe(ventas, RUTA) == None

# totales de las hojas
assert totales_hojas(RUTA) == {'Canales': 866688.47, 'Categorías': 866688.47}

# hoja de notas
assert hoja_notas(ventas, RUTA) == [('Total ventas', 866688.47), ('Pedidos', 6043.0)]

assert abs(totales_hojas(RUTA)["Canales"] - round(float(ventas["importe"].sum()), 2)) < 0.05, "la hoja de canales debe sumar el total de ventas"

print("Práctica completa: todas las comprobaciones pasan.")
