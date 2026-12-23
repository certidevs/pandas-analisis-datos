# Chuleta del módulo 9: análisis avanzado

Resamplear por tiempo, funciones de ventana e índices de dos niveles.

| Para esto | Se escribe |
|---|---|
| Ventas por día | `ventas.set_index("fecha")["importe"].resample("D").sum()` |
| Ventas por semana | `ventas.set_index("fecha")["importe"].resample("W").sum()` |
| Ventas por mes | `ventas.set_index("fecha")["importe"].resample("ME").sum()` |
| Ventas por año | `ventas.set_index("fecha")["importe"].resample("YE").sum()` |
| Recortar un periodo | `ventas.set_index("fecha").loc["2025":]["importe"].resample("ME").sum()` |
| Media móvil de siete días | `ventas.set_index("fecha")["importe"].resample("D").sum().rolling(7).mean()` |
| Máximo móvil | `ventas.set_index("fecha")["importe"].resample("D").sum().rolling(7, min_periods=1).max()` |
| Suma acumulada | `ventas.set_index("fecha")["importe"].resample("ME").sum().expanding().sum()` |
| Media que pesa más lo reciente | `ventas.set_index("fecha")["importe"].resample("D").sum().ewm(span=7).mean()` |
| Diferencia con la fila anterior | `ventas.set_index("fecha")["importe"].resample("D").sum().diff()` |
| Variación porcentual | `ventas.set_index("fecha")["importe"].resample("D").sum().pct_change()` |
| Índice con dos niveles | `ventas.set_index(["categoria", "anio"])` |
| Ordenar el índice | `multi.sort_index()` |
| Una combinación concreta | `multi.loc[("Calzado", 2025)]` |
| Un nivel entero | `multi.xs("Calzado", level="categoria")` |
| Un tramo del segundo nivel | `multi.loc[(slice(None), 2025), :]` |
| Seleccionar por nombre con IndexSlice | `multi.loc[pd.IndexSlice["Calzado", :], "importe"]` |
| Pasar un nivel a columnas | `multi["importe"].groupby(level=["categoria", "anio"]).sum().unstack("anio")` |
| Volver a una tabla plana | `multi.reset_index()` |
| Quitar un nivel del índice | `multi.reset_index("anio")` |

## Antes de recortar con dos niveles

- Un tramo con `loc` exige el índice ordenado: `sort_index()` primero.
- `resample` solo funciona con el índice de filas como fecha; si la fecha es una
  columna, pásala al índice o usa `groupby` con `dt`.
- La media móvil de siete días deja las seis primeras filas sin valor: es
  normal, no es un fallo de los datos.
