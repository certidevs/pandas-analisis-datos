# Entrada y salida de datos: CSV, Excel, Parquet, JSON y SQL

`01-entrada-y-salida-de-datos.ipynb`: el código de la lección (Formas de cargar datos externos en Pandas; Formas de exportar un DataFrame; Entregar en Excel: una tabla por hoja; Una tabla por hoja y 5 secciones más).

El catálogo de formatos del principio de la lección se deja como referencia, con su código: escribe y lee ficheros y bases de datos que no están en el repositorio. Lo que se ejecuta es el ejemplo de Excel, y escribe `informe_brujula.xlsx` y `ejemplo_malo.xlsx` en la carpeta de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 07-entradas-y-graficos/01-entrada-y-salida-de-datos/01-entrada-y-salida-de-datos.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
