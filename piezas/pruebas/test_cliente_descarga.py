"""Pruebas del cliente de descarga. No tocan la red.

    uv run python piezas/pruebas/test_cliente_descarga.py
"""

import io
import logging
import sys
import tempfile
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from cliente_descarga import DescargaFallida, descargar  # noqa: E402

CONTENIDO = b"pedido,importe\n50001,46.5\n50002,18.9\n"


class RespuestaFalsa(io.BytesIO):
    """Un `urlopen` que se puede agotar: lanza un error al leer."""

    def __init__(self, contenido: bytes, fallar_lectura: bool = False):
        super().__init__(contenido)
        self.fallar_lectura = fallar_lectura
        self.leido = 0

    def read(self, tamano=-1):
        if self.fallar_lectura:
            raise urllib.error.URLError("corte de red")
        return super().read(tamano)


def prueba_descarga_a_la_primera():
    durmieron = []
    with tempfile.TemporaryDirectory() as temporal:
        destino = Path(temporal) / "datos.csv"
        resultado = descargar(
            "https://ejemplo.com/datos.csv",
            destino,
            abrir=lambda url: RespuestaFalsa(CONTENIDO),
            dormir=durmieron.append,
        )
        assert resultado.intentos == 1, "Debería bastar un intento"
        assert resultado.bytes == len(CONTENIDO), "Los bytes no cuadran"
        assert destino.read_bytes() == CONTENIDO, "El fichero escrito no es el que se bajó"
        assert durmieron == [], "No hizo falta esperar"
    print("prueba_descarga_a_la_primera: OK")


def prueba_reintenta_y_espera_creciente():
    intentos = {"numero": 0}
    durmieron = []

    def abrir(url):
        intentos["numero"] += 1
        if intentos["numero"] < 3:
            raise urllib.error.URLError("sin red")
        return RespuestaFalsa(CONTENIDO)

    with tempfile.TemporaryDirectory() as temporal:
        resultado = descargar(
            "https://ejemplo.com/datos.csv",
            Path(temporal) / "datos.csv",
            intentos=4,
            espera=0.5,
            abrir=abrir,
            dormir=durmieron.append,
        )
        assert resultado.intentos == 3, f"Deberían hacer falta 3 intentos: {resultado.intentos}"
        assert durmieron == [0.5, 1.0], f"La espera no crece: {durmieron}"
    print("prueba_reintenta_y_espera_creciente: OK")


def prueba_se_rinde_y_lo_cuenta():
    logging.disable(logging.CRITICAL)
    intentos = {"numero": 0}

    def abrir(url):
        intentos["numero"] += 1
        raise urllib.error.URLError("seguido caído")

    try:
        with tempfile.TemporaryDirectory() as temporal:
            try:
                descargar("https://ejemplo.com/datos.csv", Path(temporal) / "datos.csv", intentos=2, abrir=abrir, dormir=lambda s: None)
            except DescargaFallida as error:
                assert "2 intentos" in str(error), f"El mensaje no dice los intentos: {error}"
            else:
                raise AssertionError("Debería lanzar DescargaFallida")
        assert intentos["numero"] == 2, "No agotó los intentos"
    finally:
        logging.disable(logging.NOTSET)
    print("prueba_se_rinde_y_lo_cuenta: OK")


def prueba_crea_la_carpeta_de_destino():
    with tempfile.TemporaryDirectory() as temporal:
        destino = Path(temporal) / "subcarpeta" / "datos.csv"
        resultado = descargar("https://ejemplo.com/datos.csv", destino, abrir=lambda url: RespuestaFalsa(CONTENIDO))
        assert destino.exists(), "No ha creado la carpeta de destino"
        assert resultado.destino == destino
    print("prueba_crea_la_carpeta_de_destino: OK")


if __name__ == "__main__":
    prueba_descarga_a_la_primera()
    prueba_reintenta_y_espera_creciente()
    prueba_se_rinde_y_lo_cuenta()
    prueba_crea_la_carpeta_de_destino()
    print("Todas las pruebas del cliente de descarga pasan")
