"""Revisión de una tabla antes de entregarla, con su informe.

Pieza lista para llevarse a un proyecto propio: mira una tabla de ventas y
devuelve lo que no cuadra. Problema es lo que impide entregar (la tabla vacía,
filas repetidas, importes negativos, importes como texto); aviso es lo que
conviene mirar (huecos, atípicos, columnas que no se usan).

Uso desde tu proyecto:

    from revision_tabla import revisar, escribir_informe

    revision = revisar(tabla, nombre="ventas", columna_importe="importe")
    escribir_informe(revision, "informe_revision.md")

Las pruebas están en `pruebas/test_revision_tabla.py`.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd


@dataclass
class Revision:
    """Lo que encontró la revisión de una tabla."""

    nombre: str
    filas: int
    problemas: list = field(default_factory=list)
    avisos: list = field(default_factory=list)

    @property
    def aprobada(self) -> bool:
        return not self.problemas


def _huecos(tabla: pd.DataFrame) -> dict:
    """Columnas con valores que faltan y cuántos son."""
    faltantes = tabla.isnull().sum()
    return {columna: int(cuantos) for columna, cuantos in faltantes.items() if cuantos}


def revisar(tabla: pd.DataFrame, nombre: str = "tabla", columna_importe: str = "importe") -> Revision:
    """Revisa la tabla y devuelve una `Revision` con problemas y avisos."""
    revision = Revision(nombre=nombre, filas=len(tabla))

    if tabla.empty:
        revision.problemas.append("La tabla no tiene ninguna fila.")
        return revision

    repetidas = int(tabla.duplicated().sum())
    if repetidas:
        revision.problemas.append(f"Hay {repetidas} filas repetidas enteras.")

    if columna_importe not in tabla.columns:
        revision.problemas.append(f"No está la columna de importes `{columna_importe}`.")
        return revision

    if not pd.api.types.is_numeric_dtype(tabla[columna_importe]):
        revision.problemas.append(
            f"La columna `{columna_importe}` no es numérica: hay importes escritos como texto."
        )
        return revision

    importes = tabla[columna_importe]
    negativos = int((importes < 0).sum())
    if negativos:
        revision.problemas.append(f"Hay {negativos} importes negativos: ¿son devoluciones?")

    if importes.isnull().any():
        revision.avisos.append(f"`{columna_importe}` tiene {int(importes.isnull().sum())} huecos.")

    cuartil_bajo = importes.quantile(0.25)
    cuartil_alto = importes.quantile(0.75)
    rango = cuartil_alto - cuartil_bajo
    if rango > 0:
        fuera = int(((importes < cuartil_bajo - 1.5 * rango) | (importes > cuartil_alto + 1.5 * rango)).sum())
        if fuera:
            revision.avisos.append(
                f"{fuera} importes se salen del rango normal (1,5 veces el rango intercuartílico)."
            )

    for columna, cuantos in _huecos(tabla).items():
        if columna != columna_importe:
            revision.avisos.append(f"`{columna}` tiene {cuantos} valores que faltan.")

    return revision


def informe_markdown(revision: Revision) -> str:
    """El informe en markdown, listo para pegar o guardar."""
    lineas = [
        f"# Revisión de la tabla: {revision.nombre}",
        "",
        f"{revision.filas} filas revisadas.",
        "",
        f"Resultado: {'aprobada' if revision.aprobada else 'no aprobada'}.",
        "",
    ]
    if revision.problemas:
        lineas += ["## Problemas", ""]
        lineas += [f"- {problema}" for problema in revision.problemas]
        lineas.append("")
    if revision.avisos:
        lineas += ["## Avisos", ""]
        lineas += [f"- {aviso}" for aviso in revision.avisos]
        lineas.append("")
    if not revision.problemas and not revision.avisos:
        lineas += ["Sin problemas ni avisos: la tabla se puede entregar.", ""]
    return "\n".join(lineas)


def escribir_informe(revision: Revision, ruta: str | Path) -> Path:
    """Guarda el informe en `ruta` y devuelve la ruta."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(informe_markdown(revision), encoding="utf-8")
    return ruta
