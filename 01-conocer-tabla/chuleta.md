# Chuleta del módulo 1: conocer una tabla

Leer un CSV, mirar la tabla y elegir lo que necesitas.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `pd.read_csv(ruta, parse_dates=["fecha"])` | Lee el CSV y convierte las fechas | |
| `df.shape` | `(filas, columnas)` | |
| `df.dtypes` | El tipo de cada columna | |
| `df.head(n)`, `df.describe()` | Las primeras filas y el resumen numérico | |
| `df["columna"]` | Una columna, como Series | |
| `df[["a", "b"]]` | Varias columnas, como tabla | |
| `df.loc[condicion, ["a", "b"]]` | Filas que cumplen la condición, por nombre | |
| `df.iloc[0:3, [1, 5]]` | Filas y columnas por posición | |
| `mascara_a & mascara_b` | Combina condiciones: entre paréntesis siempre | `(df["a"] > 1) & (df["b"] == "x")` |
| `~mascara` | La condición al revés | |
| `df["nueva"] = df["a"] * df["b"]` | Columna nueva calculada | |
| `pd.cut(df["col"], bins)` | Divide una columna numérica en tramos | |
| `df["col"].value_counts()` | Cuántas veces aparece cada valor | |
| `df.nlargest(n, "col")` | Las n filas con el valor mayor | |
| `df.sort_values("col")` | Ordena las filas | |
| `df["fecha"].dt.year`, `.dt.month` | Partes de una columna de fechas | |
| `df["col"].str.contains("texto")` | Filas cuyo texto contiene otro texto | |
| `df["col"].round(2)` | Redondea los números | |

## Recordatorios

- Sin `parse_dates`, la columna de fechas es texto y `.dt` no funciona.
- `loc` elige por nombre (etiquetas y condiciones); `iloc` elige por posición
  (números enteros, como en Python).
- Una condición suelta no se puede combinar con `and` ni `or`: usa `&` y `|`
  y pon cada condición entre paréntesis.