# Identificar y corregir errores y duplicados

`03-errores-y-duplicados.ipynb`: el código de la lección (Filas repetidas; Quitar las repetidas con drop_duplicates; Juntar líneas en vez de borrarlas; Valores imposibles y 5 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-limpieza/03-errores-y-duplicados/03-errores-y-duplicados.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
