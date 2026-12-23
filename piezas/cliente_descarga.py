"""Cliente de descarga con reintentos, espera creciente y registro.

Pieza lista para llevarse a un proyecto propio: baja un fichero de una URL,
reintenta los fallos de red con una espera que crece y deja rastro de lo que
ha hecho. No imprime nada: escribe en el registro, que decide quien la use.

Uso desde tu proyecto:

    import logging
    from cliente_descarga import descargar

    logging.basicConfig(level=logging.INFO)
    resultado = descargar("https://ejemplo.com/datos.zip", "datos.zip")
    print(resultado.intentos, resultado.bytes)

Las pruebas están en `pruebas/test_cliente_descarga.py` y no tocan la red:
pasan una función falsa en el argumento `abrir`.
"""

from __future__ import annotations

import logging
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

REGISTRO = logging.getLogger("cliente_descarga")


class DescargaFallida(Exception):
    """Se lanza cuando se agotaron los intentos."""


@dataclass
class Resultado:
    """Lo que dejó la descarga."""

    url: str
    destino: Path
    intentos: int
    bytes: int


def descargar(
    url: str,
    destino: str | Path,
    intentos: int = 3,
    espera: float = 1.0,
    abrir=urllib.request.urlopen,
    dormir=time.sleep,
    tamano_bloque: int = 65536,
) -> Resultado:
    """Descarga `url` y la escribe en `destino`.

    Reintenta hasta `intentos` veces cualquier error de red y espera
    `espera * numero` segundos entre intento y intento, para no machacar a
    quien sirve el fichero. Devuelve un `Resultado`; si todo falla, lanza
    `DescargaFallida` con el último error.
    """
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    ultimo_error: Exception | None = None
    for numero in range(1, intentos + 1):
        try:
            tamano = 0
            with abrir(url) as respuesta, destino.open("wb") as fichero:
                while True:
                    trozo = respuesta.read(tamano_bloque)
                    if not trozo:
                        break
                    fichero.write(trozo)
                    tamano += len(trozo)
            REGISTRO.info("Descargado %s en %s intentos (%s bytes)", url, numero, tamano)
            return Resultado(url=url, destino=destino, intentos=numero, bytes=tamano)
        except Exception as error:  # noqa: BLE001 - se reintenta cualquier fallo de la descarga
            ultimo_error = error
            REGISTRO.warning("Intento %d de %d falló: %s: %s", numero, intentos, type(error).__name__, error)
            if numero < intentos:
                dormir(espera * numero)
    raise DescargaFallida(f"Después de {intentos} intentos: {ultimo_error}") from ultimo_error


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) != 3:
        sys.exit("Uso: uv run python piezas/cliente_descarga.py <url> <destino>")
    resultado = descargar(sys.argv[1], sys.argv[2])
    print(f"Listo: {resultado.intentos} intentos, {resultado.bytes} bytes en {resultado.destino}")
