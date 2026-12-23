# Ventas por día, semana y mes

`01-resample.ipynb`: el código de la lección (Una fila por día con groupby; Días sin ventas: groupby los salta; Semanas y meses: qué fecha lleva cada periodo; Gráficos: diario, semanal y mensual y 3 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 09-analisis-avanzado/01-resample/01-resample.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`. La explicación paso a paso está en la lección del curso.
