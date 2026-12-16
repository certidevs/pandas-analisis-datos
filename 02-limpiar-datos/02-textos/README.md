# Unificar textos

`textos.ipynb`: el código de la lección (; Cuarenta formas de escribir diez ciudades; Espacios y minúsculas; Un diccionario de correspondencias; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-limpiar-datos/02-textos/textos.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
