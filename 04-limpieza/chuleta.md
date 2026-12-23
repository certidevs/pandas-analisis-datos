# Chuleta del módulo 4: limpieza

Valores que faltan, repetidas, valores imposibles, atípicos y códigos.

| Para esto | Se escribe |
|---|---|
| Los huecos, fila por fila | `ventas.isnull()` |
| Huecos por columna | `ventas.isnull().sum()` |
| Filas con algún hueco | `ventas[ventas.isnull().any(axis=1)]` |
| Rellenar con un valor | `ventas["ciudad"].fillna("Sin ciudad")` |
| Rellenar con la media | `ventas["importe"].fillna(ventas["importe"].mean())` |
| Quitar las filas con huecos | `ventas.dropna()` |
| Rellenar con el valor de arriba | `ventas.ffill()` |
| Rellenar por interpolación | `ventas["importe"].interpolate()` |
| Filas repetidas | `ventas.duplicated().sum()` |
| Quitar las repetidas | `ventas.drop_duplicates()` |
| Sustituir valores | `ventas["canal"].replace({"Web": "Tienda web"})` |
| Texto a número, y los que fallan a hueco | `pd.to_numeric(exportacion["Uds."], errors="coerce")` |
| Los cuartiles de una columna | `ventas["importe"].quantile([0.25, 0.5, 0.75])` |
| El límite superior por rango intercuartílico | `ventas["importe"].quantile(0.75) + 1.5 * (ventas["importe"].quantile(0.75) - ventas["importe"].quantile(0.25))` |
| La puntuación z de cada fila | `(ventas["importe"] - ventas["importe"].mean()) / ventas["importe"].std()` |
| Recortar a un tope | `ventas["importe"].clip(upper=ventas["importe"].quantile(0.99))` |
| Una variable por categoría | `pd.get_dummies(ventas["canal"])` |
| El código numérico de la categoría | `ventas["canal"].astype("category").cat.codes` |
| La columna como categórica | `ventas["canal"].astype("category")` |
| Categoría con orden propio | `pd.Categorical(ventas["canal"], categories=["Tienda", "App", "Web"], ordered=True)` |

## Antes de borrar un valor atípico

- El rango intercuartílico marca como atípicos los que se salen de
  `q1 - 1,5 * iqr` y `q3 + 1,5 * iqr`. En una tabla normal y simétrica sale
  poco más del 0,7 % de las filas; no es un filtro del 95 %.
- La puntuación z compara con la media y la desviación, y las dos se calculan
  con los atípicos dentro: con muchos atípicos, ninguno pasa de 3.
- Recortar (`clip`) deja el dato y limitas su efecto; borrarlo deja la tabla
  sin esa fila. Decide y anótalo en el informe.
