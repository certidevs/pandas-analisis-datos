# Chuleta del módulo 6: unir tablas

`merge`, `concat` y las comprobaciones que evitan totales inflados.

| Para esto | Se escribe |
|---|---|
| Unir por una clave | `lineas.merge(productos, on="producto_id")` |
| Unir conservando las filas de la izquierda | `pedidos.merge(clientes, on="cliente_id", how="left")` |
| Solo las filas con pareja | `pedidos.merge(clientes, on="cliente_id", how="inner")` |
| Comprobar la forma de la unión | `lineas.merge(productos, on="producto_id", validate="many_to_one")` |
| Marcar las que se quedan sin pareja | `pedidos.merge(clientes, on="cliente_id", how="left", indicator=True)` |
| Contar por tipo de pareja | `pedidos.merge(clientes, on="cliente_id", how="left", indicator=True)["_merge"].value_counts()` |
| Quedarse solo con las huérfanas | `pedidos.merge(clientes, on="cliente_id", how="left", indicator=True).query("_merge == 'left_only'")` |
| Evitar claves repetidas a la derecha | `pedidos.merge(clientes.drop_duplicates("cliente_id"), on="cliente_id")` |
| Poner sufijo a las columnas repetidas | `lineas.merge(productos, on="producto_id", suffixes=("", "_producto"))` |
| Unir y resumir en un paso | `lineas.merge(productos, on="producto_id", suffixes=("_linea", "_producto")).groupby("categoria")["precio_producto"].mean()` |
| Claves que están en las dos tablas | `pd.Index(pedidos["cliente_id"]).intersection(pd.Index(clientes["cliente_id"]))` |
| Claves que faltan en la otra tabla | `set(clientes["cliente_id"]) - set(pedidos["cliente_id"])` |
| Claves que no están en la derecha | `set(pedidos["cliente_id"]) - set(clientes["cliente_id"])` |
| Apilar tablas | `pd.concat([ventas.head(10), ventas.tail(10)])` |
| Apilar y llevar el origen | `pd.concat([ventas.head(10), ventas.tail(10)], keys=["a", "b"])` |
| Apilar por columnas | `pd.concat([ventas.head(5), lineas.head(5)], axis=1)` |
| Unir por el índice | `ventas.head(5).join(lineas.head(5), how="inner", lsuffix="_ventas", rsuffix="_lineas")` |
| La clave más repetida | `lineas.groupby("pedido_id").size().max()` |
| Cuántas veces se repite cada clave | `lineas.groupby("pedido_id").size().value_counts()` |

## Antes de fiarte del total

- Si la clave se repite en la tabla de la derecha, cada fila de la izquierda se
  copia por cada pareja y los importes se inflan.
- `validate="many_to_one"` y `validate="one_to_one"` fallan si la unión no es
  la que dices: es la comprobación más barata que existe.
- Después de unir, compara el número de filas y la suma del importe con lo que
  tenías antes.
