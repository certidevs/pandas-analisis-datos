# Chuleta del módulo 7: entradas, salidas y gráficos

Leer y escribir ficheros y dibujar desde un DataFrame. `temporal` es una carpeta
donde escribir; usa una tuya.

| Para esto | Se escribe |
|---|---|
| Leer un CSV | `pd.read_csv(DATOS / "ventas.csv")` |
| Leer solo algunas columnas | `pd.read_csv(DATOS / "ventas.csv", usecols=["fecha", "importe"])` |
| Leer un CSV con otro separador | `pd.read_csv(DATOS / "exportacion_pedidos.csv", sep=";")` |
| Escribir un CSV | `ventas.head().to_csv(temporal / "ventas.csv", index=False)` |
| Escribir una hoja de Excel | `ventas.head().to_excel(temporal / "informe.xlsx", index=False)` |
| Leer una hoja de Excel | `pd.read_excel(temporal / "informe.xlsx")` |
| Leer todas las hojas de Excel | `pd.read_excel(temporal / "informe.xlsx", sheet_name=None)` |
| Una tabla por hoja | `pd.ExcelWriter(temporal / "informe.xlsx")` |
| Escribir y leer Parquet | `ventas.head().to_parquet(temporal / "ventas.parquet")` |
| Leer el Parquet | `pd.read_parquet(temporal / "ventas.parquet")` |
| Escribir JSON | `ventas.head().to_json(temporal / "ventas.json", orient="records")` |
| Leer JSON | `pd.read_json(temporal / "ventas.json")` |
| Gráfico de barras | `tabla.plot.bar()` |
| Poner título al gráfico | `plt.title("Importe por canal")` |
| Poner nombres a los ejes | `plt.xlabel("Canal")` |
| Guardar el gráfico | `plt.savefig(temporal / "canales.png")` |
| Cerrar los gráficos | `plt.close("all")` |
| Líneas en el tiempo | `ventas.groupby("fecha")["importe"].sum().plot()` |
| Histograma | `ventas["importe"].plot.hist(bins=30)` |
| Dispersión | `ventas.plot.scatter(x="unidades", y="importe")` |
| Caja y bigotes por grupo | `sns.boxplot(data=ventas, x="canal", y="importe")` |
| Distribución de una columna | `sns.histplot(ventas["importe"], bins=30)` |
| Correlaciones entre columnas | `ventas[["unidades", "precio", "importe"]].corr()` |
| Mapa de calor de las correlaciones | `sns.heatmap(ventas[["unidades", "precio", "importe"]].corr())` |

## Al escribir un fichero

- Escribe y lee de vuelta antes de dar el fichero por bueno: la hoja equivocada
  y el índice incluido son los dos fallos habituales.
- Los números escritos como texto (`"68,58 €"`) se resumen mal. Deja el número en
  la celda y el formato en la celda, no el texto.
- En un flujo sin pantalla, fija el backend con `matplotlib.use("Agg")` antes de
  importar `pyplot`.
