# Dos años de ventas en diez líneas

`primer_analisis.ipynb`: el código de la lección (Leer el fichero y mirar las primeras filas; Ventas por categoría y año; Comprobar que los grupos suman el total; Dibujar la comparación y contestar; Qué pasa si olvidas parse_dates).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-conocer-tabla/01-primer-analisis/primer_analisis.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
