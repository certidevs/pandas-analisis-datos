# Chuleta del módulo 2: estructuras de datos

Series, DataFrames y tipos de columna: crear, elegir y cambiar.

| Para esto | Se escribe |
|---|---|
| Crear una Series desde una lista | `pd.Series([1, 3, 5, 7, 9])` |
| Crear una Series con índice propio | `pd.Series([10, 20], index=["a", "b"])` |
| Crear un DataFrame desde un diccionario | `pd.DataFrame({"a": [1, 2], "b": [3, 4]})` |
| Leer un CSV | `pd.read_csv(DATOS / "ventas_semana.csv")` |
| Una columna es una Series | `ventas["importe"]` |
| Varias columnas son un DataFrame | `ventas[["canal", "importe"]]` |
| Por etiqueta de fila | `ventas.loc[0, "importe"]` |
| Por posición | `ventas.iloc[0, 0]` |
| Las tres primeras filas | `ventas.head(3)` |
| El tipo de una columna | `ventas["importe"].dtype` |
| Los valores distintos de una columna | `ventas["canal"].unique()` |
| Cambiar el tipo de una columna | `ventas["unidades"].astype("float64")` |
| Columnas con valores que faltan | `ventas.isnull().sum()` |
| Renombrar una columna | `ventas.rename(columns={"importe": "total"})` |
| Añadir una columna | `ventas.assign(doble=ventas["importe"] * 2)` |
| Quitar una columna | `ventas.drop(columns=["unidades"])` |
| Filtrar filas con una condición | `ventas[ventas["importe"] > 100]` |
| El índice de filas | `ventas.index` |
| Los nombres de las columnas | `ventas.columns` |

## Dos detalles que muerden

- `ventas["importe"]` devuelve una copia y `ventas[["importe"]]` un DataFrame:
  con corchetes dobles se puede asignar sin warnings.
- Un solo valor escrito como texto convierte la columna entera en texto.
  Comprueba el tipo antes de calcular.
