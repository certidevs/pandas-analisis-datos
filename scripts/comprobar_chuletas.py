"""Comprueba que cada fila de las chuletas se ejecuta.

Recorre los `chuleta.md` de los módulos, coge el código de la segunda columna
de cada fila de la tabla y lo ejecuta con unos datos de prueba. Si una fila no
existe, lleva un argumento de otra función o falla, se para con el mensaje.

Se ejecuta desde la carpeta del repositorio:

    uv run python scripts/comprobar_chuletas.py
"""

import re
import sys
import tempfile
import time
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # las chuletas dibujan: no se pinta en pantalla
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "datos"
BACKTICKS = re.compile(r"`([^`]+)`")


def espacio():
    """Los nombres que usan las chuletas: los datos de Brújula y sus alias."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["anio"] = ventas["fecha"].dt.year
    pedidos = pd.read_csv(DATOS / "pedidos.csv", parse_dates=["fecha"])
    clientes = pd.read_csv(DATOS / "clientes.csv", parse_dates=["fecha_alta"])
    lineas = pd.read_csv(DATOS / "lineas_pedido.csv")
    productos = pd.read_csv(DATOS / "productos.csv")
    exportacion = pd.read_csv(DATOS / "exportacion_pedidos.csv", sep=";")
    return {
        "pd": pd,
        "np": np,
        "plt": plt,
        "sns": sns,
        "DATOS": DATOS,
        "ventas": ventas,
        "pedidos": pedidos,
        "clientes": clientes,
        "lineas": lineas,
        "productos": productos,
        "exportacion": exportacion,
        "df": ventas.head(50),
        "s": ventas["importe"],
        "tabla": ventas.groupby("canal")["importe"].sum().round(2),
        "multi": ventas.set_index(["categoria", "anio"]).sort_index(),
        "temporal": Path(tempfile.mkdtemp(prefix="chuleta_")),
        "time": time,
    }


def filas_de_chuleta(ruta: Path):
    """Las filas de todas las tablas del markdown, con su código."""
    for numero, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), start=1):
        texto = linea.strip()
        if not texto.startswith("|"):
            continue
        celdas = [celda.strip() for celda in texto.strip("|").split("|")]
        if len(celdas) < 2 or set(celdas[0]) <= set("-: "):
            continue  # la línea de la cabecera o el separador
        codigo = BACKTICKS.search(celdas[1])
        if codigo is None:
            continue  # la fila no lleva código: es prosa
        yield numero, codigo.group(1).strip()


def comprobar():
    """Devuelve la lista de fallos y el número de filas de código probadas."""
    fallos = []
    probadas = 0
    for chuleta in sorted(RAIZ.glob("0*/chuleta.md")):
        nombres = espacio()
        for numero, codigo in filas_de_chuleta(chuleta):
            probadas += 1
            try:
                exec(compile(codigo, f"{chuleta.name}:{numero}", "exec"), nombres)  # noqa: S102
            except Exception as error:  # noqa: BLE001
                fallos.append(f"{chuleta.relative_to(RAIZ)} fila {numero}: {type(error).__name__}: {error}\n    {codigo}")
    if probadas == 0:
        return ["No se ha encontrado ninguna fila con código en los chuleta.md"], probadas
    return fallos, probadas


if __name__ == "__main__":
    problemas, probadas = comprobar()
    if problemas:
        print("Filas de chuleta que no se ejecutan:")
        for problema in problemas:
            print(f"  {problema}")
        sys.exit(1)
    print(f"Listo: las {probadas} filas de código de las chuletas se ejecutan")
