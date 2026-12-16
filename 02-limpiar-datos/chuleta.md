# Chuleta del módulo 2: limpiar datos

Convierte textos en números, unifica textos y fechas, y encuentra lo que estorba.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `pd.to_numeric(col, errors="coerce")` | Texto a número; lo que no se puede, `NaN` | importes con coma |
| `col.str.replace("€", "", regex=False)` | Cambia texto por texto | quitar el símbolo |
| `col.str.strip()`, `.str.lower()`, `.str.title()` | Espacios de los extremos y mayúsculas | |
| `col.str.contains("/")` | Dónde aparece un texto | separar formatos de fecha |
| `col.str.extract(r"\d+")` | Saca un patrón del texto | |
| `col.map(DICCIONARIO)` | Cambia cada valor por otro; lo que no está, `NaN` | ciudades |
| `col.replace(VALOR, OTRO)` | Cambio puntual | |
| `col.fillna("Valor")` | Rellena los huecos | |
| `col.isna()`, `col.notna()` | Dónde falta el dato | |
| `pd.to_datetime(col, format="mixed", dayfirst=True)` | Fechas en varios formatos | |
| `df.duplicated()` | Filas repetidas (la primera no cuenta) | |
| `df.drop_duplicates()` | Quita las repetidas | |
| `col.between(1, 20)` | Dónde el valor está en el rango | |
| `col.astype("Int64")` | Entero con huecos permitido | |
| `df.pipe(funcion)` | Encadena pasos de limpieza legibles | `df.pipe(convertir_importe)` |

## El orden que funciona

1. Lee y pon nombres de columnas cortos y sin espacios.
2. Convierte números e importes; cuenta los `NaN` antes de decidir qué hacer.
3. Convierte fechas; dos formatos se separan con `.str.contains` y se unen
   después.
4. Unifica textos con un diccionario de correspondencias.
5. Quita repetidas e imposibles al final, con el motivo escrito.
6. Escribe cada paso como función y únelas con `pipe`: la limpieza se puede
   repetir con los datos del mes que viene.