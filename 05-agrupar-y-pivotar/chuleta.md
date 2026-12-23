# Chuleta del módulo 5: agrupar y pivotar

Dividir, aplicar y combinar, con `groupby`, `agg` y `pivot_table`.

| Para esto | Se escribe |
|---|---|
| Dividir por una columna | `ventas.groupby("canal")` |
| Sumar por grupo | `ventas.groupby("canal")["importe"].sum()` |
| Varias medidas de golpe | `ventas.groupby("canal")["importe"].agg(["sum", "mean", "count"])` |
| Medidas con nombre | `ventas.groupby("canal")["importe"].agg(total="sum", medio="mean")` |
| El grupo vuelve a ser columna | `ventas.groupby("canal")["importe"].sum().reset_index()` |
| Pedidos distintos por grupo | `ventas.groupby("canal")["pedido_id"].nunique()` |
| El grupo con más importe | `ventas.groupby("canal")["importe"].sum().idxmax()` |
| Porcentaje sobre el total | `100 * ventas.groupby("canal")["importe"].sum() / ventas["importe"].sum()` |
| El total del grupo en cada fila | `ventas["importe"] / ventas.groupby("canal")["importe"].transform("sum")` |
| Quedarse con los grupos grandes | `ventas.groupby("canal").filter(lambda grupo: len(grupo) > 1000)` |
| Tabla dinámica | `ventas.pivot_table(index="categoria", columns="anio", values="importe", aggfunc="sum")` |
| Tabla dinámica con totales | `ventas.pivot_table(index="categoria", columns="anio", values="importe", aggfunc="sum", margins=True, margins_name="Total")` |
| Recuento de dos columnas | `pd.crosstab(ventas["canal"], ventas["categoria"])` |
| De ancho a largo | `ventas.melt(id_vars=["canal"], value_vars=["importe", "precio"])` |
| De filas a columnas | `ventas.groupby(["canal", "categoria"])["importe"].sum().unstack("categoria")` |
| Filtrar antes de agrupar | `ventas[ventas["anio"] == 2025].groupby("categoria")["importe"].sum()` |
| Ordenar el resultado | `ventas.groupby("categoria")["importe"].sum().sort_values(ascending=False)` |

## Comprobar que el resumen cuadra

- La suma de los grupos debe ser el total de la tabla.
- `count()` cuenta filas y `nunique()` cuenta valores distintos: un pedido con
  tres productos cuenta tres veces con `count` y una con `nunique`.
- Sumar todas las columnas de golpe suma también las que no deben sumarse:
  elige las columnas antes de agrupar.
