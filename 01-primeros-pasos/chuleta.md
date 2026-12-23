# Chuleta del módulo 1: primeros pasos

Leer el CSV, mirarlo y resumirlo por grupo. En las filas de la tabla, `DATOS`
es la carpeta `datos` del repositorio; en tu proyecto será la ruta de tus datos.

| Para esto | Se escribe |
|---|---|
| Leer un CSV y leer la fecha como fecha | `pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])` |
| Mirar las primeras filas | `ventas.head()` |
| Filas y columnas | `ventas.shape` |
| Los nombres de las columnas | `list(ventas.columns)` |
| El tipo de cada columna | `ventas.dtypes` |
| El resumen numérico | `ventas.describe()` |
| El importe total | `ventas["importe"].sum()` |
| El importe medio | `ventas["importe"].mean()` |
| Contar filas por categoría | `ventas["categoria"].value_counts()` |
| Sumar por categoría | `ventas.groupby("categoria")["importe"].sum()` |
| Sumar por dos columnas | `ventas.groupby(["anio", "categoria"])["importe"].sum()` |
| Pasar el año a columnas | `ventas.groupby(["anio", "categoria"])["importe"].sum().unstack("anio")` |
| Ordenar el resultado | `ventas.groupby("categoria")["importe"].sum().sort_values(ascending=False)` |
| Comprobar que los grupos suman el total | `ventas.groupby("categoria")["importe"].sum().sum()` |
| Dibujar barras | `ventas.groupby("categoria")["importe"].sum().plot.bar()` |
| Poner título al gráfico | `plt.title("Importe por categoría")` |
| Guardar el gráfico | `plt.savefig(temporal / "categorias.png")` |
| Cerrar los gráficos | `plt.close("all")` |

## Tres comprobaciones antes de dar un número por bueno

- La suma de los grupos debe ser el total de la tabla. Si no cuadra, hay filas
  sin categoría o la columna no es numérica.
- `value_counts()` cuenta filas; `nunique()` cuenta valores distintos.
- Antes de agrupar por fecha, comprueba el tipo de la columna: si es texto,
  `groupby` agrupa por texto y no por tiempo.
