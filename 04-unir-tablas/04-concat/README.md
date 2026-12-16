# Apilar ficheros con concat

`concat.ipynb`: el código de la lección (Me mandan un fichero por mes; Un fichero llega con otro nombre; Comprobar las columnas antes de juntar; El error que no avisa: dos columnas con huecos; Arreglarlo y saber de dónde viene cada fila).

Escribe doce CSV por mes en la carpeta `mensuales/` de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-unir-tablas/04-concat/concat.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
