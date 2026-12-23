# Chuleta del módulo 8: rendimiento y buenas prácticas

Medir, elegir tipos y escribir pasos que se leen de arriba abajo.

| Para esto | Se escribe |
|---|---|
| Los bytes que ocupan la tabla | `ventas.memory_usage(deep=True).sum()` |
| Los bytes de cada columna | `ventas.memory_usage(deep=True)` |
| Texto repetido como categoría | `ventas["canal"].astype("category")` |
| Varias columnas a la vez | `ventas.astype({"canal": "category", "categoria": "category"})` |
| Leer con los tipos de Arrow | `pd.read_csv(DATOS / "ventas.csv", dtype_backend="pyarrow")` |
| Leer solo lo que se usa | `pd.read_csv(DATOS / "ventas.csv", usecols=["importe"])` |
| Un filtro rápido | `ventas.query("importe > 100")` |
| Un cálculo rápido | `ventas.eval("importe * unidades")` |
| Encadenar dos pasos | `ventas.assign(total=ventas["importe"] * 2).query("total > 100")` |
| Un paso con nombre | `ventas.pipe(lambda tabla: tabla[tabla["importe"] > 100])` |
| Agrupar en tramos con poco código | `pd.cut(ventas["importe"], 5)` |
| Una regla con nombre | `pd.Series("sin clasificar", index=ventas.index, dtype="string").case_when([(ventas["importe"] > 200, "alto")])` |
| Cuánto tarda un paso | `time.perf_counter()` |
| Una copia explícita | `ventas.head().copy()` |

## Medir antes de cambiar

- `memory_usage(deep=True)` cuenta el contenido de las columnas de texto; sin
  `deep=True` solo cuenta los punteros y el ahorro no se ve.
- `query` y `eval` evitan crear columnas intermedias; en tablas pequeñas la
  diferencia no se nota y el código manda.
- Las medidas de tiempo cambian con el hardware: compara tu versión con la
  anterior en la misma máquina, no con la de otro.
