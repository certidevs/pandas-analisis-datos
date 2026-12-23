"""Práctica 2: Resumir y dibujar

Módulo Entradas, salidas y gráficos. Curso pandas para análisis de datos (CertiDevs).

Un resumen por canal y su gráfico: barras con `df.plot.bar` y el PNG
guardado en una carpeta temporal. Un gráfico se comprueba como una tabla:
cuántas barras salen y si el fichero se ha escrito de verdad.

Rellena cada función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-entradas-y-graficos/practicas/practica_2.py

Las comprobaciones del final fallan hasta que las resuelvas todas. La solución
está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path
import tempfile
import pandas as pd

import matplotlib

matplotlib.use("Agg")  # el gráfico se escribe en un fichero, no se pinta en pantalla
import matplotlib.pyplot as plt

DATOS = Path(__file__).resolve().parents[3] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

temporal = Path(tempfile.mkdtemp(prefix="practica_grafico_"))


def por_canal(ventas):
    """El importe total por canal, con dos decimales"""
    return ventas.groupby("canal")["importe"].sum().round(2)


def barras(resumen):
    """Dibuja las barras del resumen y devuelve el número de barras"""
    eje = resumen.plot.bar()
    return len(eje.patches)


def guardar_png(resumen, ruta):
    """Guarda el gráfico en `ruta` como PNG y devuelve True si el fichero existe y no está vacío"""
    plt.figure(figsize=(6, 3))
    resumen.plot.bar()
    plt.tight_layout()
    plt.savefig(ruta)
    plt.close()
    return bool(ruta.exists() and ruta.stat().st_size > 0)


def mediana_por_canal(ventas):
    """La mediana del importe de cada canal, con dos decimales"""
    return ventas.groupby("canal")["importe"].median().round(2)


# ---- Comprobaciones: fallan hasta que la práctica esté resuelta ----

# Web vende más que App y App más que la tienda
resumen = por_canal(ventas)
assert resumen["Web"] > resumen["App"] > resumen["Tienda"]

# el resumen tiene tres canales
assert len(resumen) == 3

# el gráfico dibuja tres barras
assert barras(resumen) == 3

# el PNG se escribe
assert guardar_png(resumen, temporal / "canales.png") is True

# la mediana de la tienda es 44,90
assert mediana_por_canal(ventas)["Tienda"] == 44.9
print("Práctica completa: todas las comprobaciones pasan.")
