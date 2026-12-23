# Módulo 6. Unir tablas

Unir dos tablas con `merge`, apilarlas con `concat`, encontrar las filas que se
quedan sin pareja y comprobar que una clave repetida no infla los totales.

| Lección | Carpeta |
|---|---|
| Combinación de DataFrames: merge, concat y reindex | [`01-operaciones-de-conjuntos`](01-operaciones-de-conjuntos/) |
| Filas sin pareja | [`02-filas-sin-pareja`](02-filas-sin-pareja/) |
| Claves repetidas y totales inflados | [`03-claves-repetidas`](03-claves-repetidas/) |

Los tres cuadernos trabajan con `datos/pedidos.csv`, `datos/lineas_pedido.csv`,
`datos/clientes.csv` y `datos/ventas.csv`, que se descargan con
`uv run python datos/descargar.py`.

Además de las lecciones hay una [chuleta](chuleta.md) con `merge`, `concat` y
las comprobaciones que evitan totales inflados, y una carpeta
[`practicas/`](practicas/) con dos prácticas nuevas y sus soluciones en
`practicas/soluciones/`.
