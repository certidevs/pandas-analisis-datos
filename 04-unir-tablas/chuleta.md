# Chuleta del módulo 4: unir tablas

`merge`, las filas sin pareja y `concat`.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `pd.merge(izq, der, on="clave")` | Une por la columna indicada | |
| `how="inner"` | Solo las filas con pareja en las dos tablas | |
| `how="left"` | Todas las de la izquierda; sin pareja, `NaN` | |
| `how="right"` | Todas las de la derecha | |
| `how="outer"` | Todas las filas, de las dos tablas | |
| `suffixes=("_x", "_y")` | Nombres de las columnas repetidas | |
| `validate="many_to_one"` | pandas se detiene si la unión no es la que dices | |
| `indicator=True` | Añade la columna `_merge`: `left_only`, `both`, `right_only` | |
| `pd.concat([a, b])` | Apila tablas una debajo de otra | |
| `pd.concat([a, b], ignore_index=True)` | Apila y renumera las filas | |
| `df["col"].nunique()` | Valores distintos, para comprobar claves | |
| `df["col"].isin(lista)` | Dónde el valor está en la lista | |

## Las tres comprobaciones después de cada unión

1. ¿Cuántas filas tiene el resultado? Contra lo que esperas.
2. ¿Sigue sumando el importe de siempre? Si sube, la unión duplicó filas.
3. ¿Hay `NaN` donde no deberían? Con `indicator` ves quién se quedó sin
   pareja.

## Ojo con las claves repetidas

Si la clave se repite en una de las tablas, cada pareja la multiplica: muchos
a muchos. Antes de unir, resume la tabla del detalle (agrupa y suma) o usa
`validate` para que pandas te avise.