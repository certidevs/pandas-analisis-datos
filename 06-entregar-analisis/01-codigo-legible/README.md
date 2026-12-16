# Código que se lee de arriba abajo

`codigo_legible.ipynb`: el código de la lección (La pregunta de la tienda; Variables sueltas, un cálculo difícil de seguir; Una operación por línea; pd.col y select: la forma actual; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 06-entregar-analisis/01-codigo-legible/codigo_legible.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
