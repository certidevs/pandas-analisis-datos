# Introducción e instalación de pandas

`02-instalacion.ipynb`: el código de la lección (¿Qué es Pandas?; Para qué sirve Pandas; ¿Cuándo usar Numpy y cuándo usar Pandas?; Resumen de los principales métodos de Pandas).

Las órdenes de instalación (`pip`, `uv` y `conda`) están en el cuaderno como texto; lo que se ejecuta es lo que se puede comprobar aquí. Al final escribe `personas.csv`, `tabla.csv` y `personas.xlsx` en la carpeta de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-primeros-pasos/02-instalacion/02-instalacion.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
