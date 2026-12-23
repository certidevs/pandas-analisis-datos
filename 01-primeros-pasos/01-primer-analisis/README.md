# Dos años de ventas en diez líneas

`01-primer-analisis.ipynb`: el código de la lección (La pregunta de la tienda; Leer el fichero y mirar las primeras filas; Ventas por categoría y año; Comprobar que los grupos suman el total y 4 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-primeros-pasos/01-primer-analisis/01-primer-analisis.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
