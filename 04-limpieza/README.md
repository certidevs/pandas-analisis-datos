# Módulo 4. Limpieza

Valores que faltan, filas repetidas, valores imposibles y atípicos, y cómo
dejar los datos listos para resumir. El módulo acaba con una limpieza escrita
como funciones, que se puede volver a ejecutar sobre un fichero nuevo.

| Lección | Carpeta |
|---|---|
| Identificación de valores faltantes | [`01-valores-faltantes`](01-valores-faltantes/) |
| Tratamiento de valores faltantes | [`02-tratar-valores-faltantes`](02-tratar-valores-faltantes/) |
| Identificar y corregir errores y duplicados | [`03-errores-y-duplicados`](03-errores-y-duplicados/) |
| Identificar y corregir valores atípicos | [`04-outliers`](04-outliers/) |
| Codificación de variables categóricas a numéricas | [`05-codificacion-categoricas`](05-codificacion-categoricas/) |
| Una limpieza que se puede repetir | [`06-limpieza-repetible`](06-limpieza-repetible/) |

Cinco de los seis cuadernos trabajan con `datos/exportacion_pedidos.csv`, una
exportación sin limpiar con los errores de una de verdad. Se descarga con
`uv run python datos/descargar.py`.

Además de las lecciones hay una [chuleta](chuleta.md) con la detección y el
trato de los datos sucios, el [`utilidades/`](utilidades/) con una limpieza
reutilizable y una carpeta [`practicas/`](practicas/) con tres prácticas nuevas
y sus soluciones en `practicas/soluciones/`.
