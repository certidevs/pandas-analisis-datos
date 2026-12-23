# Tratamiento de valores faltantes

`02-tratar-valores-faltantes.ipynb`: el código de la lección (¿Por qué se deben tratar los valores faltantes?; Borrar, rellenar o marcar; Rellenar con la media no sirve aquí; Tratamiento de valores faltantes en columnas numéricas y 3 secciones más).

Las celdas que imputan con `sklearn` son las de la lección: `scikit-learn` está en las bibliotecas del repositorio.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-limpieza/02-tratar-valores-faltantes/02-tratar-valores-faltantes.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
