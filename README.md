# pandas-analisis-datos

Código, datos y prácticas del curso **pandas para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos de cada lección,
ejecutables de principio a fin con los datos de Brújula, y algún extra para
practicar. **No sustituye al curso**: las explicaciones, las capturas y los
retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Conocer una tabla | 5 | [`01-conocer-tabla`](01-conocer-tabla/) |
| 2. Limpiar datos | 6 | [`02-limpiar-datos`](02-limpiar-datos/) |
| 3. Agrupar y resumir | 4 | [`03-agrupar-resumir`](03-agrupar-resumir/) |
| 4. Unir tablas | 4 | [`04-unir-tablas`](04-unir-tablas/) |
| 5. Analizar el tiempo | 4 | [`05-tiempo`](05-tiempo/) |
| 6. Entregar el análisis | 4 | [`06-entregar-analisis`](06-entregar-analisis/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el cuaderno de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Módulo 1. Conocer una tabla

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Dos años de ventas en diez líneas | `01-primer-analisis` | `primer_analisis.ipynb` |
| DataFrame, Series y tipos de columna | `02-dataframe-series` | `dataframe_series.ipynb` |
| Elegir filas y columnas con loc e iloc | `03-seleccionar` | `seleccionar.ipynb` |
| Filtrar filas con condiciones | `04-filtrar` | `filtrar.ipynb` |
| Calcular columnas nuevas | `05-calcular-columnas` | `calcular_columnas.ipynb` |

### Módulo 2. Limpiar datos

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Convertir textos en números | `01-tipos-numeros` | `tipos-numeros.ipynb` |
| Unificar textos | `02-textos` | `textos.ipynb` |
| Fechas en dos formatos | `03-fechas` | `fechas.ipynb` |
| Valores que faltan | `04-valores-faltan` | `valores-faltan.ipynb` |
| Filas repetidas y valores imposibles | `05-repetidos-imposibles` | `repetidos.ipynb` |
| Una limpieza que se puede repetir | `06-limpieza-repetible` | `limpieza.ipynb` y `utilidades/` |

### Módulo 3. Agrupar y resumir

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Agrupar con groupby | `01-groupby` | `agrupar.ipynb` |
| Resumir en dos pasos | `02-resumir-dos-pasos` | `resumir.ipynb` |
| Porcentajes y los mejores de cada grupo | `03-porcentajes-ranking` | `porcentajes.ipynb` |
| Tablas dinámicas con pivot_table | `04-tabla-dinamica` | `tabla_dinamica.ipynb` |

### Módulo 4. Unir tablas

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Unir dos tablas con merge | `01-merge` | `merge.ipynb` |
| Filas sin pareja | `02-filas-sin-pareja` | `filas_sin_pareja.ipynb` |
| Claves repetidas y totales inflados | `03-claves-repetidas` | `claves_repetidas.ipynb` |
| Apilar ficheros con concat | `04-concat` | `concat.ipynb` |

### Módulo 5. Analizar el tiempo

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Ventas por día, semana y mes | `01-resample` | `ventas_tiempo.ipynb` |
| Comparar con el mes y el año anterior | `02-comparar-periodos` | `comparar_periodos.ipynb` |
| Medias móviles y días fuera de lo normal | `03-medias-moviles` | `medias_moviles.ipynb` |
| Clientes que vuelven según su primera compra | `04-clientes-cohortes` | `cohortes.ipynb` |

### Módulo 6. Entregar el análisis

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Código que se lee de arriba abajo | `01-codigo-legible` | `codigo_legible.ipynb` |
| Tablas grandes y código lento | `02-rendimiento` | `rendimiento.ipynb` |
| Entregar los resultados en Excel | `03-exportar-excel` | `exportar_excel.ipynb` |
| De una pregunta abierta a tres conclusiones | `04-caso-completo` | `caso_completo.ipynb` |

Cada módulo termina con una carpeta `practicas/` con prácticas nuevas y sus
soluciones en `practicas/soluciones/`. Los módulos 1 a 5 llevan además una
[chuleta](01-conocer-tabla/chuleta.md) con las funciones que más se usan.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-conocer-tabla/01-primer-analisis/primer_analisis.ipynb > /dev/null
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado
  (`resultados/buenas.csv`, los CSV por mes de `concat`, `informe_brujula.xlsx`,
  `ventas.parquet`). Esos ficheros no están en el repositorio: `.gitignore`
  los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de
  error, y en el curso esas celdas fallan. Aquí el error se captura con `try` y
  `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos y ejecuta todos los cuadernos y todos los
scripts del repositorio. Las prácticas, que se rellenan a mano, solo se
comprueban de que compilan; lo que se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso (el informe
anual). Eso está en el campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.