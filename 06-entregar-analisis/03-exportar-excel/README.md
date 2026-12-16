# Entregar los resultados en Excel

`exportar_excel.ipynb`: el código de la lección (La petición de Dirección; Una tabla por hoja; Dar formato con openpyxl; Leer de vuelta y comprobar los totales; y 2 secciones más).

Escribe `informe_brujula.xlsx` y `ejemplo_malo.xlsx` en la carpeta de la lección.

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 06-entregar-analisis/03-exportar-excel/exportar_excel.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
