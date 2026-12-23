# Chuleta del módulo 3: manipulación

Columnas nuevas, filtros, texto, estadística y fechas.

| Para esto | Se escribe |
|---|---|
| Operar sobre la columna entera | `ventas["importe"] * 1.21` |
| Columna nueva | `ventas.assign(importe_iva=ventas["importe"] * 1.21)` |
| Renombrar una columna | `ventas.rename(columns={"importe": "total"})` |
| Añadir y quitar a la vez | `ventas.assign(total=ventas["importe"] * 2).drop(columns=["unidades"])` |
| Aplicar una función a la columna | `ventas["importe"].apply(round)` |
| Sustituir valores con un diccionario | `ventas["canal"].map({"Web": "web", "App": "app"})` |
| Agrupar en tramos | `pd.cut(ventas["importe"], [0, 50, 100, 1000])` |
| Filtrar con una condición | `ventas[ventas["canal"] == "Web"]` |
| Dos condiciones a la vez | `ventas[(ventas["canal"] == "Web") & (ventas["importe"] > 100)]` |
| Alternativas con isin | `ventas[ventas["canal"].isin(["Web", "App"])]` |
| Un rango con between | `ventas[ventas["importe"].between(50, 100)]` |
| Un filtro escrito como texto | `ventas.query("canal == 'Web' and importe > 100")` |
| Ordenar por una columna | `ventas.sort_values("importe", ascending=False)` |
| Las diez filas más grandes | `ventas.nlargest(10, "importe")` |
| Texto en mayúsculas | `ventas["ciudad"].str.upper()` |
| Quitar espacios de los textos | `ventas["ciudad"].str.strip()` |
| Filtrar por contenido | `ventas[ventas["producto"].str.contains("Mochila")]` |
| Resumen de una columna numérica | `ventas["importe"].describe()` |
| Contar los valores que hay | `ventas["canal"].value_counts()` |
| Leer una fecha | `pd.to_datetime(ventas["fecha"])` |
| El año de una fecha | `ventas["fecha"].dt.year` |
| El nombre del mes | `ventas["fecha"].dt.month_name()` |
| Días entre la primera y la última venta | `(ventas["fecha"].max() - ventas["fecha"].min()).days` |

## El `&` y el `or` de las columnas

Con dos condiciones se usa `&` y `|`, entre paréntesis, no `and` ni `or`:
esos dos operadores no saben comparar columna con columna.
