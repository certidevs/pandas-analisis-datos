# Módulo 2. Limpiar datos

Una exportación real con sus errores: textos en números, fechas en dos
formatos, valores que faltan, filas repetidas y valores imposibles, y una
limpieza que se puede repetir.

| Lección | Carpeta |
|---|---|
| Convertir textos en números | [`01-tipos-numeros`](01-tipos-numeros/) |
| Unificar textos | [`02-textos`](02-textos/) |
| Fechas en dos formatos | [`03-fechas`](03-fechas/) |
| Valores que faltan | [`04-valores-faltan`](04-valores-faltan/) |
| Filas repetidas y valores imposibles | [`05-repetidos-imposibles`](05-repetidos-imposibles/) |
| Una limpieza que se puede repetir | [`06-limpieza-repetible`](06-limpieza-repetible/) |

Todos los cuadernos trabajan con `datos/exportacion_pedidos.csv`, una
exportación sin limpiar con `;` como separador y errores a propósito; se
descarga con `uv run python datos/descargar.py`.

La lección de limpieza repetible escribe `resultados/buenas.csv` y
`resultados/buenas.parquet` en su carpeta, y en [`utilidades/`](utilidades/)
hay la función de limpieza lista para reutilizar en otros trabajos.

Además de las lecciones hay una [chuleta](chuleta.md) con las funciones de
limpieza y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y
sus soluciones en `practicas/soluciones/`.