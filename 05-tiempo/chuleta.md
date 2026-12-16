# Chuleta del módulo 5: analizar el tiempo

Fechas, periodos con `resample` y comparaciones.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `pd.to_datetime(col)` | Convierte texto en fechas | |
| `df["fecha"].dt.year`, `.dt.month`, `.dt.day` | Partes de la fecha | |
| `df.set_index("fecha")` | La fecha como índice, requisito de `resample` | |
| `serie.resample("D").sum()` | Una fila por día | |
| `serie.resample("W").sum()` | Una fila por semana | |
| `serie.resample("MS").sum()` | Una fila por mes (MS: month start) | |
| `serie.resample("D").mean()` | Media por día | |
| `serie.pct_change() * 100` | Cambio porcentual con el periodo anterior | |
| `serie.rolling(7).mean()` | Media móvil de 7 periodos | |
| `df.groupby(df["fecha"].dt.year)` | Agrupa por año | |
| `serie.idxmax()` | La fecha del valor mayor | |
| `pd.Timestamp("2025-03-15")` | Una fecha exacta para elegir fila | |

## Recordatorios

- `groupby` salta los días sin ventas; `resample` los conserva con cero o
  `NaN`, según la operación. Para una serie temporal completa, `resample`.
- La fecha del periodo es el inicio: `resample("MS")` marca el día 1 de cada
  mes.
- `rolling(7)` necesita 7 valores: los primeros 6 días salen `NaN`.
- La media centrada usa días que aún no han pasado: para decidir sobre hoy,
  usa una media que termine hoy.
- Comprobar el periodo incompleto: el último mes o semana puede estar a medio
  rellenar; márcalo antes de comparar.