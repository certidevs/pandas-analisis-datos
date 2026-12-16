# Convertir textos en números

`tipos-numeros.ipynb`: el código de la lección (Leer el fichero y ponerle nombres cortos; Sumar una columna de texto; Quitar el símbolo y cambiar la coma; Un valor que no es número; Contar antes de decidir).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-limpiar-datos/01-tipos-numeros/tipos-numeros.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
