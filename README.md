# pandas-analisis-datos

Código, datos y prácticas del curso **Análisis de datos con pandas** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan al itinerario de Data Analytics.

Aquí está el material de trabajo del curso: el cuaderno de cada lección,
ejecutable de principio a fin con los datos de Brújula, y algún extra para
practicar. **No sustituye al curso**: las explicaciones, las capturas y
los retos evaluables están en el campus.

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
| 1. Primeros pasos | 2 | [`01-primeros-pasos`](01-primeros-pasos/) |
| 2. Estructuras de datos | 3 | [`02-estructuras`](02-estructuras/) |
| 3. Manipulación | 5 | [`03-manipulacion`](03-manipulacion/) |
| 4. Limpieza | 6 | [`04-limpieza`](04-limpieza/) |
| 5. Agrupar y pivotar | 3 | [`05-agrupar-y-pivotar`](05-agrupar-y-pivotar/) |
| 6. Unir tablas | 3 | [`06-unir-tablas`](06-unir-tablas/) |
| 7. Entradas, salidas y gráficos | 4 | [`07-entradas-y-graficos`](07-entradas-y-graficos/) |
| 8. Rendimiento y buenas prácticas | 3 | [`08-rendimiento`](08-rendimiento/) |
| 9. Análisis avanzado | 5 | [`09-analisis-avanzado`](09-analisis-avanzado/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Dos años de ventas en diez líneas | [`01-primer-analisis`](01-primeros-pasos/01-primer-analisis/) | `01-primer-analisis.ipynb` |
| Introducción e instalación de pandas | [`02-instalacion`](01-primeros-pasos/02-instalacion/) | `02-instalacion.ipynb` |
| Series | [`01-series`](02-estructuras/01-series/) | `01-series.ipynb` |
| DataFrames | [`02-dataframes`](02-estructuras/02-dataframes/) | `02-dataframes.ipynb` |
| Tipos de datos en DataFrames | [`03-tipos-de-datos`](02-estructuras/03-tipos-de-datos/) | `03-tipos-de-datos.ipynb` |
| Manipulación de DataFrames | [`01-manipular-dataframes`](03-manipulacion/01-manipular-dataframes/) | `01-manipular-dataframes.ipynb` |
| Filtrar filas con condiciones | [`02-filtrar-ordenar`](03-manipulacion/02-filtrar-ordenar/) | `02-filtrar-ordenar.ipynb` |
| Operaciones de texto y categóricas | [`03-texto-y-categoricas`](03-manipulacion/03-texto-y-categoricas/) | `03-texto-y-categoricas.ipynb` |
| Operaciones matemáticas y estadísticas | [`04-matematicas-y-estadisticas`](03-manipulacion/04-matematicas-y-estadisticas/) | `04-matematicas-y-estadisticas.ipynb` |
| Operaciones con fechas | [`05-fechas`](03-manipulacion/05-fechas/) | `05-fechas.ipynb` |
| Identificación de valores faltantes | [`01-valores-faltantes`](04-limpieza/01-valores-faltantes/) | `01-valores-faltantes.ipynb` |
| Tratamiento de valores faltantes | [`02-tratar-valores-faltantes`](04-limpieza/02-tratar-valores-faltantes/) | `02-tratar-valores-faltantes.ipynb` |
| Identificar y corregir errores y duplicados | [`03-errores-y-duplicados`](04-limpieza/03-errores-y-duplicados/) | `03-errores-y-duplicados.ipynb` |
| Identificar y corregir valores atípicos | [`04-outliers`](04-limpieza/04-outliers/) | `04-outliers.ipynb` |
| Codificación de variables categóricas a numéricas | [`05-codificacion-categoricas`](04-limpieza/05-codificacion-categoricas/) | `05-codificacion-categoricas.ipynb` |
| Una limpieza que se puede repetir | [`06-limpieza-repetible`](04-limpieza/06-limpieza-repetible/) | `06-limpieza-repetible.ipynb` |
| GroupBy y agregaciones | [`01-groupby`](05-agrupar-y-pivotar/01-groupby/) | `01-groupby.ipynb` |
| Tablas dinámicas y reestructuración | [`02-tablas-dinamicas`](05-agrupar-y-pivotar/02-tablas-dinamicas/) | `02-tablas-dinamicas.ipynb` |
| Porcentajes y los mejores de cada grupo | [`03-porcentajes-ranking`](05-agrupar-y-pivotar/03-porcentajes-ranking/) | `03-porcentajes-ranking.ipynb` |
| Combinación de DataFrames: merge, concat y reindex | [`01-operaciones-de-conjuntos`](06-unir-tablas/01-operaciones-de-conjuntos/) | `01-operaciones-de-conjuntos.ipynb` |
| Filas sin pareja | [`02-filas-sin-pareja`](06-unir-tablas/02-filas-sin-pareja/) | `02-filas-sin-pareja.ipynb` |
| Claves repetidas y totales inflados | [`03-claves-repetidas`](06-unir-tablas/03-claves-repetidas/) | `03-claves-repetidas.ipynb` |
| Entrada y salida de datos: CSV, Excel, Parquet, JSON y SQL | [`01-entrada-y-salida-de-datos`](07-entradas-y-graficos/01-entrada-y-salida-de-datos/) | `01-entrada-y-salida-de-datos.ipynb` |
| Integración de pandas con Matplotlib | [`02-matplotlib`](07-entradas-y-graficos/02-matplotlib/) | `02-matplotlib.ipynb` |
| Integración con Seaborn | [`03-seaborn`](07-entradas-y-graficos/03-seaborn/) | `03-seaborn.ipynb` |
| De una pregunta abierta a tres conclusiones | [`04-caso-completo`](07-entradas-y-graficos/04-caso-completo/) | `04-caso-completo.ipynb` |
| Rendimiento: medir antes de optimizar | [`01-optimizacion`](08-rendimiento/01-optimizacion/) | `01-optimizacion.ipynb` |
| Buenas prácticas: código que se lee de arriba abajo | [`02-buenas-practicas`](08-rendimiento/02-buenas-practicas/) | `02-buenas-practicas.ipynb` |
| Novedades de pandas: Copy-on-Write, PyArrow y case_when | [`03-novedades-de-pandas`](08-rendimiento/03-novedades-de-pandas/) | `03-novedades-de-pandas.ipynb` |
| Ventas por día, semana y mes | [`01-resample`](09-analisis-avanzado/01-resample/) | `01-resample.ipynb` |
| Comparar con el mes y el año anterior | [`02-comparar-periodos`](09-analisis-avanzado/02-comparar-periodos/) | `02-comparar-periodos.ipynb` |
| Funciones de ventana: medias móviles, expanding y ewm | [`03-funciones-ventana`](09-analisis-avanzado/03-funciones-ventana/) | `03-funciones-ventana.ipynb` |
| Clientes que vuelven según su primera compra | [`04-clientes-cohortes`](09-analisis-avanzado/04-clientes-cohortes/) | `04-clientes-cohortes.ipynb` |
| MultiIndex: índices jerárquicos | [`05-multiindex`](09-analisis-avanzado/05-multiindex/) | `05-multiindex.ipynb` |

### Prácticas y chuletas

Cada módulo termina con su carpeta `practicas/`: prácticas nuevas, distintas de
las de la lección y de sus retos, con el enunciado al principio y las
comprobaciones al final que fallan hasta que las resuelves. Su solución está en
`practicas/soluciones/`. Cada módulo lleva también una `chuleta.md` con la
sintaxis que más se usa, fila a fila ejecutable.

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Primeros pasos | [`practicas/`](01-primeros-pasos/practicas/) | [`chuleta.md`](01-primeros-pasos/chuleta.md) |
| 2. Estructuras de datos | [`practicas/`](02-estructuras/practicas/) | [`chuleta.md`](02-estructuras/chuleta.md) |
| 3. Manipulación | [`practicas/`](03-manipulacion/practicas/) | [`chuleta.md`](03-manipulacion/chuleta.md) |
| 4. Limpieza | [`practicas/`](04-limpieza/practicas/) | [`chuleta.md`](04-limpieza/chuleta.md) y [`utilidades/limpieza_exportacion.py`](04-limpieza/utilidades/limpieza_exportacion.py) |
| 5. Agrupar y pivotar | [`practicas/`](05-agrupar-y-pivotar/practicas/) | [`chuleta.md`](05-agrupar-y-pivotar/chuleta.md) |
| 6. Unir tablas | [`practicas/`](06-unir-tablas/practicas/) | [`chuleta.md`](06-unir-tablas/chuleta.md) |
| 7. Entradas, salidas y gráficos | [`practicas/`](07-entradas-y-graficos/practicas/) | [`chuleta.md`](07-entradas-y-graficos/chuleta.md) |
| 8. Rendimiento y buenas prácticas | [`practicas/`](08-rendimiento/practicas/) | [`chuleta.md`](08-rendimiento/chuleta.md) |
| 9. Análisis avanzado | [`practicas/`](09-analisis-avanzado/practicas/) | [`chuleta.md`](09-analisis-avanzado/chuleta.md) |

### Piezas para llevarse

En [`piezas/`](piezas/) hay tres piezas que las lecciones no dan, con sus
pruebas: un cliente de descarga con reintentos y registro, un revisor de tablas
con su informe y un esqueleto de aplicación de análisis.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-agrupar-y-pivotar/01-groupby/01-groupby.ipynb > /dev/null
```

Y las prácticas, desde la carpeta del módulo:

```bash
cd 05-agrupar-y-pivotar
uv run python practicas/practica_1.py
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado
  (`informe_brujula.xlsx`, `resultados/buenas.csv`, los CSV por mes de
  `mensuales/`, los Parquet de las lecciones de rendimiento). No están en el
  repositorio: `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de
  error, y en el curso esas celdas fallan. Aquí el error se captura con `try` y
  `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos, comprueba las listas y las chuletas,
ejecuta las pruebas de las piezas, las soluciones de las prácticas y todos los
cuadernos. Las prácticas, que se rellenan a mano, se comprueban de que fallan
sin resolver; lo que se ejecuta es su solución.

Ningún ejemplo de este repositorio llama a un modelo ni a una API de pago, así
que ninguno gasta saldo. Las pruebas van con datos y respuestas escritas a mano.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.
