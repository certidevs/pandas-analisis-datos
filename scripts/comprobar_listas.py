"""Comprueba que los enlaces de los markdown apuntan a ficheros y carpetas reales.

Recorre todos los `.md` del repositorio, saca los enlaces relativos
(`[texto](ruta)`) y comprueba que el destino existe: carpeta si el enlace
acaba en `/`, fichero en caso contrario. Los enlaces a internet y las anclas
internas (`#...`) se ignoran.

Se ejecuta desde la carpeta del repositorio:

    uv run python scripts/comprobar_listas.py
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ENLACE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def destino_relativo(md: Path, enlace: str):
    """La ruta del destino relativa al repositorio, o None si no se comprueba."""
    enlace = enlace.split("#", 1)[0].strip()
    if not enlace or enlace.startswith(("http://", "https://", "mailto:")):
        return None
    return (md.parent / enlace).resolve()


def comprobar_enlaces() -> list:
    rotos = []
    for md in sorted(RAIZ.rglob("*.md")):
        if ".venv" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8")
        for enlace in ENLACE.findall(texto):
            destino = destino_relativo(md, enlace)
            if destino is None:
                continue
            if not destino.exists():
                rotos.append(f"{md.relative_to(RAIZ)}: {enlace} (no existe {destino.relative_to(RAIZ)})")
    return rotos


def comprobar_carpetas_listadas() -> list:
    """Cada carpeta de lección y de prácticas debe aparecer en el README de su módulo."""
    faltan = []
    for modulo in sorted(p for p in RAIZ.glob("0*/") if p.is_dir()):
        readme = modulo / "README.md"
        if not readme.exists():
            faltan.append(f"{modulo.name}/: falta el README del módulo")
            continue
        texto = readme.read_text(encoding="utf-8")
        for carpeta in sorted(d for d in modulo.iterdir() if d.is_dir()):
            if carpeta.name not in texto:
                faltan.append(f"{modulo.name}/README.md: no menciona la carpeta {carpeta.name}/")
    return faltan


def comprobar_cuadernos_listados() -> list:
    """Cada cuaderno debe estar en el README de su lección."""
    faltan = []
    for readme in sorted(RAIZ.glob("0*/*/README.md")):
        texto = readme.read_text(encoding="utf-8")
        for cuaderno in sorted(readme.parent.glob("*.ipynb")):
            if cuaderno.name not in texto:
                faltan.append(f"{readme.relative_to(RAIZ)}: no menciona {cuaderno.name}")
    return faltan


def comprobar() -> list:
    return comprobar_enlaces() + comprobar_carpetas_listadas() + comprobar_cuadernos_listados()


if __name__ == "__main__":
    problemas = comprobar()
    if problemas:
        print("Listas del repositorio con problemas:")
        for problema in problemas:
            print(f"  {problema}")
        sys.exit(1)
    print("Listo: los enlaces y las carpetas de las tablas existen")
