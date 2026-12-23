# Novedades de pandas: Copy-on-Write, PyArrow y case_when

`03-novedades-de-pandas.ipynb`: el código de la lección (De qué venimos; Copy-on-Write: el modelo mental; `ArrowDtype` y `dtype_backend`; Texto: `str`, `string` y `string[pyarrow]` y 6 secciones más).

Al final escribe un Parquet para probar los tipos de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 08-rendimiento/03-novedades-de-pandas/03-novedades-de-pandas.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
