"""Práctica 3: Atípicos y códigos

Módulo Limpieza. Curso pandas para análisis de datos (CertiDevs).

La exportación ya está leída y con el importe convertido en número: esa
parte está hecha. Falta lo demás del módulo: contar los importes que se salen
del rango normal con el rango intercuartílico y con la puntuación z, y pasar la
categoría a números para poder meterla en un modelo.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-limpieza/practicas/practica_3.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

limpio = pd.read_csv(DATOS / "exportacion_pedidos.csv", sep=";")
limpio.columns = [c.strip() for c in limpio.columns]
limpio["importe"] = (
    limpio["Importe (EUR)"]
    .astype(str)
    .str.replace("€", "", regex=False)
    .str.strip()
    .str.replace(",", ".", regex=False)
    .astype(float)
)


def atipicos_iqr(tabla):
    """El número de importes fuera de q1 - 1,5 * iqr y q3 + 1,5 * iqr"""
    raise NotImplementedError


def atipicos_z(tabla):
    """El número de importes a más de tres desviaciones de la media"""
    raise NotImplementedError


def categorias(tabla):
    """La lista ordenada de las categorías que aparecen, con la que no es del catálogo"""
    raise NotImplementedError


def columnas_codificadas(tabla):
    """El número de columnas que sale de convertir la categoría en variables binarias"""
    raise NotImplementedError


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# la exportación tiene 1545 filas
assert len(limpio) == 1545

# el rango intercuartílico marca 81 importes fuera
assert atipicos_iqr(limpio) == 81

# la puntuación z marca 35
assert atipicos_z(limpio) == 35

# y una categoría no es del catálogo
assert "N/D" in categorias(limpio)

# la codificación deja 7 columnas
assert columnas_codificadas(limpio) == 7
print("Práctica completa: todas las comprobaciones pasan.")
