# Módulo 8. Rendimiento y buenas prácticas

Medir antes de optimizar, memoria de cada columna, Copy-on-Write, backend
PyArrow y un código que se lee de arriba abajo.

| Lección | Carpeta |
|---|---|
| Rendimiento: medir antes de optimizar | [`01-optimizacion`](01-optimizacion/) |
| Buenas prácticas: código que se lee de arriba abajo | [`02-buenas-practicas`](02-buenas-practicas/) |
| Novedades de pandas: Copy-on-Write, PyArrow y case_when | [`03-novedades-de-pandas`](03-novedades-de-pandas/) |

Los tres cuadernos trabajan con `datos/ventas.csv`, que se descarga con
`uv run python datos/descargar.py`. Las medidas de tiempo y de memoria salen en
tu máquina: cambian con el hardware.

Además de las lecciones hay una [chuleta](chuleta.md) con las funciones de
rendimiento y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y
sus soluciones en `practicas/soluciones/`.
