# Una limpieza que se puede repetir

`limpieza.ipynb`: el código de la lección (; Un paso, una función; Ordenar los pasos con pipe; Devolver dos tablas; y 3 secciones más).

Al final escribe `resultados/buenas.csv` y `resultados/buenas.parquet` en la carpeta de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-limpiar-datos/06-limpieza-repetible/limpieza.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
