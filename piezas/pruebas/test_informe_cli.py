"""Pruebas del esqueleto de aplicación.

    uv run python piezas/pruebas/test_informe_cli.py
"""

import logging
import sys
import tempfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from informe_cli import cargar, configurar_registro, main, resumen  # noqa: E402


def entrada_de_prueba(carpeta: Path) -> Path:
    """Un CSV pequeño con las tres columnas que usa el comando."""
    ruta = carpeta / "ventas.csv"
    pd.DataFrame(
        {
            "pedido_id": [50001, 50002, 50003, 50004],
            "fecha": ["2024-03-01", "2024-11-05", "2025-03-01", "2025-06-15"],
            "canal": ["Web", "App", "Web", "Tienda"],
            "importe": [46.5, 120.0, 260.0, 18.9],
        }
    ).to_csv(ruta, index=False)
    return ruta


def prueba_carga_y_resumen():
    with tempfile.TemporaryDirectory() as temporal:
        tabla = cargar(entrada_de_prueba(Path(temporal)))
        assert len(tabla) == 4, "No ha leído todas las filas"
        assert str(tabla["fecha"].dtype).startswith("datetime"), "La fecha debería ser fecha"
        agrupado = resumen(tabla)
        assert list(agrupado.columns) == ["canal", "anio", "importe", "filas"], list(agrupado.columns)
        assert round(float(agrupado["importe"].sum()), 2) == 445.4, "El total no cuadra"
    print("prueba_carga_y_resumen: OK")


def prueba_comando_completo():
    configurar_registro("WARNING")
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal)
        entrada = entrada_de_prueba(carpeta)
        salida = carpeta / "resultados"
        codigo = main(["--entrada", str(entrada), "--salida", str(salida)])
        assert codigo == 0, f"El comando debería salir bien: {codigo}"
        assert (salida / "resumen.csv").exists(), "Falta el resumen"
        assert (salida / "informe.md").exists(), "Falta el informe"
        leido = pd.read_csv(salida / "resumen.csv")
        assert len(leido) == 4, f"Debería haber un resumen por canal y año: {leido}"
        assert "Importe total: 445.4" in (salida / "informe.md").read_text(encoding="utf-8")
    print("prueba_comando_completo: OK")


def prueba_sin_fichero_de_entrada():
    configurar_registro("CRITICAL")
    with tempfile.TemporaryDirectory() as temporal:
        codigo = main(["--entrada", str(Path(temporal) / "no.csv"), "--salida", temporal])
        assert codigo == 2, f"Debería avisar del fichero que falta: {codigo}"
    print("prueba_sin_fichero_de_entrada: OK")


def prueba_tabla_vacia():
    configurar_registro("CRITICAL")
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal)
        ruta = carpeta / "vacio.csv"
        pd.DataFrame({"pedido_id": [], "fecha": [], "canal": [], "importe": []}).to_csv(ruta, index=False)
        codigo = main(["--entrada", str(ruta), "--salida", str(carpeta / "salida")])
        assert codigo == 2, f"Debería avisar de la tabla vacía: {codigo}"
    print("prueba_tabla_vacia: OK")


if __name__ == "__main__":
    logging.disable(logging.CRITICAL)
    prueba_carga_y_resumen()
    prueba_comando_completo()
    prueba_sin_fichero_de_entrada()
    prueba_tabla_vacia()
    print("Todas las pruebas del esqueleto de aplicación pasan")
