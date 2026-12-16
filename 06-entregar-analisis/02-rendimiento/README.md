# Tablas grandes y código lento

`rendimiento.ipynb`: el código de la lección (La pregunta del bucle; Medir cada versión antes de cambiar nada; Operar sobre la columna entera; El error típico: asignar dentro del bucle; Memoria: category y columnas que hacen falta).

Escribe `ventas.parquet` en la carpeta de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 06-entregar-analisis/02-rendimiento/rendimiento.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
