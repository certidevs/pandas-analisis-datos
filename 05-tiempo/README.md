# Módulo 5. Analizar el tiempo

Ventas por día, semana y mes con `resample`, comparar con el mes y el año
anterior, medias móviles para ver qué días se salen de lo normal y cohortes de
clientes según su primera compra.

| Lección | Carpeta |
|---|---|
| Ventas por día, semana y mes | [`01-resample`](01-resample/) |
| Comparar con el mes y el año anterior | [`02-comparar-periodos`](02-comparar-periodos/) |
| Medias móviles y días fuera de lo normal | [`03-medias-moviles`](03-medias-moviles/) |
| Clientes que vuelven según su primera compra | [`04-clientes-cohortes`](04-clientes-cohortes/) |

Los cuadernos trabajan con `datos/ventas.csv`, y el de cohortes también con
`datos/pedidos.csv` y `datos/clientes.csv`; todos se descargan con `uv run
python datos/descargar.py`.

Además de las lecciones hay una [chuleta](chuleta.md) con fechas, `resample` y
`rolling` y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y
sus soluciones en `practicas/soluciones/`.