# Módulo 4. Unir tablas

Unir tablas con `merge`, decidir qué hacer con las filas que no tienen pareja,
cuidado con las claves repetidas y apilar ficheros con `concat`.

| Lección | Carpeta |
|---|---|
| Unir dos tablas con merge | [`01-merge`](01-merge/) |
| Filas sin pareja | [`02-filas-sin-pareja`](02-filas-sin-pareja/) |
| Claves repetidas y totales inflados | [`03-claves-repetidas`](03-claves-repetidas/) |
| Apilar ficheros con concat | [`04-concat`](04-concat/) |

Los cuadernos trabajan con `datos/ventas.csv`, `datos/pedidos.csv`,
`datos/lineas_pedido.csv`, `datos/productos.csv`, `datos/clientes.csv` y
`datos/opiniones.csv`, según la lección; todos se descargan con `uv run python
datos/descargar.py`.

La lección de `concat` escribe doce CSV por mes en la carpeta `mensuales/` de
su lección.

Además de las lecciones hay una [chuleta](chuleta.md) con `merge`, `how` y
`concat` y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y
sus soluciones en `practicas/soluciones/`.