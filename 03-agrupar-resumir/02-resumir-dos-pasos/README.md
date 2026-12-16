# Resumir en dos pasos

`resumir.ipynb`: el código de la lección (La media que parece la respuesta; Una fila por pedido; Media y mediana por canal; Pocos pedidos grandes tiran de la media; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 03-agrupar-resumir/02-resumir-dos-pasos/resumir.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
