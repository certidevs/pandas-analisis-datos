# Medias móviles y días fuera de lo normal

`medias_moviles.ipynb`: el código de la lección (Una media que se mueve con los días; Ventana de 7 y de 28 días; Media centrada: necesita días que aún no han pasado; Días que se alejan de su media; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-tiempo/03-medias-moviles/medias_moviles.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
