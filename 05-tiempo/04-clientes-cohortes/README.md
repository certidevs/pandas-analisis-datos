# Clientes que vuelven según su primera compra

`cohortes.ipynb`: el código de la lección (Cuándo llegó cada cliente; Cuántos clientes hay en cada cohorte; Compras por meses desde el primer pedido; Porcentaje sobre el tamaño de cada cohorte; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-tiempo/04-clientes-cohortes/cohortes.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
