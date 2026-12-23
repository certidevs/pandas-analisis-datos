# Piezas para llevarse a un proyecto propio

Tres piezas que las lecciones no dan, cada una con sus pruebas. No forman parte
de ninguna lección: son material de trabajo para cuando montes tu propio
proyecto.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`cliente_descarga.py`](cliente_descarga.py) | Un cliente de descarga con reintentos, espera creciente y registro | [`pruebas/test_cliente_descarga.py`](pruebas/test_cliente_descarga.py) |
| [`revision_tabla.py`](revision_tabla.py) | Un revisor de tablas que escribe su informe en markdown | [`pruebas/test_revision_tabla.py`](pruebas/test_revision_tabla.py) |
| [`informe_cli.py`](informe_cli.py) | Un esqueleto de aplicación: comandos, configuración y registro | [`pruebas/test_informe_cli.py`](pruebas/test_informe_cli.py) |

Las pruebas se ejecutan desde la carpeta del repositorio y no usan la red: el
cliente de descarga recibe una función falsa en lugar de abrir la conexión.

```bash
uv run python piezas/pruebas/test_cliente_descarga.py
uv run python piezas/pruebas/test_revision_tabla.py
uv run python piezas/pruebas/test_informe_cli.py
```

Para ver el esqueleto funcionando, con los datos del curso:

```bash
uv run python piezas/informe_cli.py --entrada datos/ventas.csv --salida resultados/
```

Ninguna pieza de este repositorio llama a un modelo ni a una API de pago: las
pruebas y el flujo de GitHub trabajan con datos y respuestas escritas a mano.
