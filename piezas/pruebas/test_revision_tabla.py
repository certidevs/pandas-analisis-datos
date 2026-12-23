"""Pruebas de la revisión de tablas.

    uv run python piezas/pruebas/test_revision_tabla.py
"""

import sys
import tempfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from revision_tabla import escribir_informe, informe_markdown, revisar  # noqa: E402


def tabla_limpia():
    return pd.DataFrame(
        {
            "pedido_id": [50001, 50002, 50003, 50004],
            "canal": ["Web", "App", "Tienda", "Web"],
            "importe": [46.5, 120.0, 18.9, 260.0],
        }
    )


def prueba_tabla_aprobada():
    revision = revisar(tabla_limpia(), "ventas")
    assert revision.aprobada, f"No debería tener problemas: {revision.problemas}"
    assert revision.filas == 4
    print("prueba_tabla_aprobada: OK")


def prueba_tabla_vacia():
    revision = revisar(tabla_limpia().iloc[0:0], "vacia")
    assert not revision.aprobada
    assert any("fila" in problema for problema in revision.problemas), revision.problemas
    print("prueba_tabla_vacia: OK")


def prueba_filas_repetidas():
    tabla = pd.concat([tabla_limpia(), tabla_limpia().head(1)], ignore_index=True)
    revision = revisar(tabla, "repetidas")
    assert not revision.aprobada
    assert any("repetidas" in problema for problema in revision.problemas), revision.problemas
    print("prueba_filas_repetidas: OK")


def prueba_importes_como_texto():
    tabla = tabla_limpia().astype({"importe": "string"})
    revision = revisar(tabla, "texto")
    assert not revision.aprobada
    assert any("texto" in problema for problema in revision.problemas), revision.problemas
    print("prueba_importes_como_texto: OK")


def prueba_importes_negativos():
    tabla = tabla_limpia()
    tabla.loc[0, "importe"] = -46.5
    revision = revisar(tabla, "negativos")
    assert not revision.aprobada
    assert any("negativos" in problema for problema in revision.problemas), revision.problemas
    print("prueba_importes_negativos: OK")


def prueba_huecos_y_atipicos_son_avisos():
    tabla = tabla_limpia()
    tabla.loc[1, "canal"] = pd.NA
    tabla.loc[2, "importe"] = 5000.0
    revision = revisar(tabla, "huecos")
    assert revision.aprobada, "Los huecos y los atípicos avisan, no bloquean"
    assert len(revision.avisos) >= 2, revision.avisos
    print("prueba_huecos_y_atipicos_son_avisos: OK")


def prueba_sin_columna_de_importes():
    revision = revisar(tabla_limpia().drop(columns=["importe"]), "sin-columna")
    assert not revision.aprobada
    assert any("importe" in problema for problema in revision.problemas), revision.problemas
    print("prueba_sin_columna_de_importes: OK")


def prueba_informe():
    revision = revisar(tabla_limpia(), "ventas")
    texto = informe_markdown(revision)
    assert "Revisión de la tabla: ventas" in texto
    assert "aprobada" in texto
    with tempfile.TemporaryDirectory() as temporal:
        ruta = escribir_informe(revision, Path(temporal) / "informe.md")
        assert ruta.exists(), "El informe no se ha escrito"
        assert "4 filas revisadas" in ruta.read_text(encoding="utf-8")
    print("prueba_informe: OK")


if __name__ == "__main__":
    prueba_tabla_aprobada()
    prueba_tabla_vacia()
    prueba_filas_repetidas()
    prueba_importes_como_texto()
    prueba_importes_negativos()
    prueba_huecos_y_atipicos_son_avisos()
    prueba_sin_columna_de_importes()
    prueba_informe()
    print("Todas las pruebas de la revisión de tablas pasan")
