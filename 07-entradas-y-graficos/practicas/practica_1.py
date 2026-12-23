"""Práctica 1: Leer y escribir

Módulo Entradas, salidas y gráficos. Curso pandas para análisis de datos (CertiDevs).

Escribe y lee de verdad: un CSV, un libro de Excel con dos hojas y un
Parquet. Los ficheros se escriben en una carpeta temporal, así la práctica no
deja nada en el repositorio. Comprueba siempre leyendo el resultado de vuelta:
un fichero escrito puede no ser el que creías.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-entradas-y-graficos/practicas/practica_1.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path
import tempfile
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

tabla = ventas.head(500)
resumen = ventas.groupby("canal")["importe"].sum().round(2).reset_index()
temporal = Path(tempfile.mkdtemp(prefix="practica_escritura_"))


def escribir_csv(tabla, ruta):
    """Escribe la tabla en `ruta` como CSV y devuelve cuántas filas tiene al leerla de vuelta"""
    raise NotImplementedError


def escribir_libro(tabla, resumen, ruta):
    """Escribe en `ruta` un libro con las hojas Ventas y Canales y devuelve sus nombres"""
    raise NotImplementedError


def ir_y_volver(tabla, ruta):
    """Escribe la tabla en `ruta` como Parquet y devuelve True si al leerla la suma del importe es la misma"""
    raise NotImplementedError


def tipo_fecha():
    """El tipo de la columna fecha al leer el CSV sin `parse_dates`"""
    raise NotImplementedError


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# las tablas de trabajo se preparan fuera de las funciones
assert len(tabla) == 500 and len(resumen) == 3

# el CSV se lee con las mismas filas
assert escribir_csv(tabla, temporal / "a.csv") == 500

# el libro tiene las dos hojas
assert escribir_libro(tabla, resumen, temporal / "a.xlsx") == ["Ventas", "Canales"]

# el Parquet cuadra con la tabla
assert ir_y_volver(tabla, temporal / "a.parquet") is True

# sin parse_dates la fecha es texto
assert tipo_fecha() == "str"
print("Práctica completa: todas las comprobaciones pasan.")
