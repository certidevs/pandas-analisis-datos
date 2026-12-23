"""Esqueleto de aplicación de análisis: comandos, configuración y registro.

Pieza lista para llevarse a un proyecto propio: un comando que lee una tabla,
la limpia con `revision_tabla`, escribe un resumen en CSV y un informe en
markdown, y devuelve un código de salida que se puede usar en un flujo
automático. Está escrita para crecer: cada paso es una función y `main` solo
las ordena.

Uso desde tu proyecto:

    uv run python informe_cli.py --entrada datos/ventas.csv --salida resultados/

Y en tus pruebas:

    from informe_cli import main

    assert main(["--entrada", "ventas.csv", "--salida", "/tmp/salida"]) == 0

Las pruebas están en `pruebas/test_informe_cli.py`.
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

import pandas as pd

REGISTRO = logging.getLogger("informe")

CODIGO_BIEN = 0
CODIGO_DATOS = 2


def configurar_registro(nivel: str = "INFO") -> None:
    """Deja el registro listo, con un formato legible en la terminal."""
    logging.basicConfig(
        level=getattr(logging, nivel.upper(), logging.INFO),
        format="%(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
        force=True,
    )


def cargar(entrada: Path) -> pd.DataFrame:
    """Lee el CSV de entrada y deja la fecha como fecha."""
    tabla = pd.read_csv(entrada, parse_dates=["fecha"])
    REGISTRO.info("Leídas %d filas de %s", len(tabla), entrada)
    return tabla


def resumen(tabla: pd.DataFrame) -> pd.DataFrame:
    """El importe por canal y por año, con las filas de cada grupo."""
    tabla = tabla.assign(anio=tabla["fecha"].dt.year)
    salida = (
        tabla.groupby(["canal", "anio"])
        .agg(importe=("importe", "sum"), filas=("pedido_id", "count"))
        .round(2)
        .reset_index()
    )
    return salida.sort_values(["anio", "importe"], ascending=[True, False])


def escribir(resumen_tabla: pd.DataFrame, salida: Path) -> tuple[Path, Path]:
    """Escribe el resumen en CSV y el informe en markdown. Devuelve las dos rutas."""
    salida.mkdir(parents=True, exist_ok=True)
    ruta_csv = salida / "resumen.csv"
    ruta_informe = salida / "informe.md"
    resumen_tabla.to_csv(ruta_csv, index=False)
    lineas = [
        "# Informe del resumen",
        "",
        f"{len(resumen_tabla)} filas de resumen, una por canal y año.",
        "",
        f"Importe total: {round(float(resumen_tabla['importe'].sum()), 2)}.",
        "",
        "El detalle está en `resumen.csv`.",
        "",
    ]
    ruta_informe.write_text("\n".join(lineas), encoding="utf-8")
    REGISTRO.info("Escritos %s y %s", ruta_csv, ruta_informe)
    return ruta_csv, ruta_informe


def construir_argumentos() -> argparse.ArgumentParser:
    """Los argumentos de la línea de comandos."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--entrada", required=True, help="CSV de entrada, con fecha, canal e importe")
    parser.add_argument("--salida", required=True, help="Carpeta donde escribir el resumen y el informe")
    parser.add_argument("--nivel", default="INFO", help="Nivel del registro: DEBUG, INFO o WARNING")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Ejecuta el comando. Devuelve 0 si salió bien y 2 si faltan los datos."""
    argumentos = construir_argumentos().parse_args(argv)
    configurar_registro(argumentos.nivel)
    entrada = Path(argumentos.entrada)
    salida = Path(argumentos.salida)
    if not entrada.exists():
        REGISTRO.error("No está el fichero de entrada: %s", entrada)
        return CODIGO_DATOS
    tabla = cargar(entrada)
    if tabla.empty:
        REGISTRO.error("La tabla de entrada está vacía")
        return CODIGO_DATOS
    escribir(resumen(tabla), salida)
    return CODIGO_BIEN


if __name__ == "__main__":
    raise SystemExit(main())
