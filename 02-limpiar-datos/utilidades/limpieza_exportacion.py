"""Limpieza repetible de la exportación de pedidos de Brújula.

Copia este fichero a tu proyecto e impórtalo donde lo necesites:

```python
from limpieza_exportacion import limpiar_exportacion

tabla = limpiar_exportacion("ruta/a/exportacion_pedidos.csv")
```

La función hace, en este orden:

1. Lee el CSV con `;` como separador y quita los espacios de los nombres de
   las columnas.
2. Quita las filas repetidas enteras.
3. Convierte el importe (coma decimal y símbolo de euro) en número.
4. Convierte las unidades en número entero.
5. Convierte las fechas, que vienen en dos formatos: `dd/mm/aaaa` y
   `aaaa-mm-dd`.
6. Unifica las ciudades (espacios y mayúsculas de más) y deja "Sin ciudad"
   las que faltan; unifica las categorías con el nombre del catálogo.
7. Descarta las filas con unidades imposibles (fuera de 1 a 20), categorías
   que no están en el catálogo (como `N/D`), fechas o importes que no se
   pueden leer.

Ejecutado como script, se comprueba contra los datos de Brújula del
repositorio:

    uv run python 02-limpiar-datos/utilidades/limpieza_exportacion.py
"""

from pathlib import Path

import pandas as pd

CIUDADES = {
    "barcelona": "Barcelona",
    "madrid": "Madrid",
    "valencia": "Valencia",
    "sevilla": "Sevilla",
    "bilbao": "Bilbao",
    "zaragoza": "Zaragoza",
    "granada": "Granada",
    "oviedo": "Oviedo",
    "a coruña": "A Coruña",
    "málaga": "Málaga",
}

CATEGORIAS = {
    "accesorios": "Accesorios",
    "ropa": "Ropa",
    "mochilas": "Mochilas",
    "acampada": "Acampada",
    "electrónica": "Electrónica",
    "calzado": "Calzado",
}

NOMBRES = {
    "Nº Pedido": "pedido_id",
    "Fecha": "fecha",
    "Ciudad": "ciudad",
    "canal": "canal",
    "Categoría": "categoria",
    "Producto": "producto",
    "Uds.": "unidades",
    "Precio": "precio",
    "Dto": "dto",
    "Importe (EUR)": "importe_texto",
}


def limpiar_exportacion(ruta) -> pd.DataFrame:
    """Devuelve la exportación limpia, con una fila por pedido válido."""
    crudo = pd.read_csv(ruta, sep=";", encoding="utf-8-sig")
    crudo.columns = crudo.columns.str.strip()
    tabla = crudo.rename(columns=NOMBRES)

    # 2. filas repetidas enteras
    tabla = tabla[~tabla.duplicated()].copy()

    # 3. importe: quitar el símbolo y cambiar la coma decimal por punto
    sin_simbolo = tabla["importe_texto"].astype(str).str.replace("€", "", regex=False).str.strip()
    tabla["importe"] = pd.to_numeric(sin_simbolo.str.replace(",", ".", regex=False), errors="coerce")

    # 4. unidades: número entero; lo que no se pueda leer queda vacío
    tabla["unidades"] = pd.to_numeric(tabla["unidades"], errors="coerce").astype("Int64")

    # 5. fechas: dos formatos en la misma columna
    tabla["fecha"] = pd.to_datetime(tabla["fecha"], format="mixed", dayfirst=True, errors="coerce")

    # 6. ciudades y categorías unificadas
    ciudad = tabla["ciudad"].astype(str).str.strip().str.lower().map(CIUDADES)
    tabla["ciudad"] = ciudad.fillna("Sin ciudad")
    categoria = tabla["categoria"].astype(str).str.strip().str.lower().map(CATEGORIAS)
    tabla["categoria"] = categoria

    # 7. descartar lo imposible
    unidades_imposibles = tabla["unidades"].notna() & ~tabla["unidades"].between(1, 20)
    descartar = (
        unidades_imposibles
        | tabla["categoria"].isna()
        | tabla["fecha"].isna()
        | tabla["importe"].isna()
    )
    return tabla[~descartar].drop(columns=["importe_texto"]).reset_index(drop=True)


def comprobar() -> None:
    """Comprueba la función contra los datos de Brújula del repositorio."""
    ruta = Path(__file__).resolve().parents[2] / "datos" / "exportacion_pedidos.csv"
    tabla = limpiar_exportacion(ruta)

    assert len(tabla) == 1452, "deben quedar 1452 filas limpias"
    assert not tabla.duplicated().any(), "no puede quedar ninguna fila repetida"
    assert tabla["categoria"].isin(CATEGORIAS.values()).all(), "toda categoría debe estar en el catálogo"
    assert tabla["unidades"].dropna().between(1, 20).all(), "las unidades deben estar entre 1 y 20"
    assert tabla["fecha"].notna().all(), "todas las fechas deben leerse"
    assert (tabla["importe"] > 0).all(), "todos los importes deben ser positivos"
    assert round(float(tabla["importe"].sum()), 2) == 102171.40, "el total limpiado debe cuadrar"
    assert (tabla["ciudad"] == "Sin ciudad").sum() == 57, "deben quedar 57 filas sin ciudad"
    print("Utilidad de limpieza: todas las comprobaciones pasan.")


if __name__ == "__main__":
    comprobar()