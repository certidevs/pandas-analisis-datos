# Ventas por día, semana y mes

`ventas_tiempo.ipynb`: el código de la lección (Una fila por día con groupby; Días sin ventas: groupby los salta; Semanas y meses: qué fecha lleva cada periodo; Gráficos: diario, semanal y mensual; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-tiempo/01-resample/ventas_tiempo.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
