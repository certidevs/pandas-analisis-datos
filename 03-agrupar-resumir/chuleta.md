# Chuleta del módulo 3: agrupar y resumir

`groupby`, agregados con nombre, porcentajes y tablas dinámicas.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `df.groupby("col")` | Divide las filas por valor de la columna | |
| `df.groupby(["a", "b"])` | Divide por la combinación de dos columnas | |
| `grupo["col"].sum()` | Suma por grupo | |
| `grupo["col"].mean()`, `.count()`, `.nunique()` | Media, filas y valores distintos por grupo | |
| `df.agg(total=("col", "sum"), media=("col", "mean"))` | Varias medidas con nombre | |
| `resultado.reset_index()` | La columna del grupo vuelve a ser columna | |
| `df.sort_values("col", ascending=False)` | Ordena el resultado | |
| `grupo["col"].idxmax()` | La clave del grupo con el valor mayor | |
| `100 * x / x.sum()` | Porcentaje sobre el total | |
| `df.pivot_table(index="a", columns="b", values="v", aggfunc="sum")` | Tabla dinámica | |
| `df[df["col"] == x].groupby("y")` | Filtra antes de agrupar | |

## Comprobar que el resumen cuadra

- La suma de los grupos debe ser el total de la tabla: `grupo.sum().sum()`
  contra `df["col"].sum()`.
- `count()` cuenta filas; `nunique()` cuenta valores distintos. Un pedido con
  tres productos cuenta 3 veces con `count` y 1 vez con `nunique`.
- Sumar todas las columnas de golpe (`df.groupby("col").sum()`) suma también
  las columnas que no deberían sumarse: elige las columnas antes de agrupar.