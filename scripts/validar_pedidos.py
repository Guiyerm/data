"""Detecta pedidos duplicados en el CSV ficticio sin modificarlo."""

import csv
from pathlib import Path


def reportar_duplicados(ruta_csv):
    vistos = set()

    with ruta_csv.open(encoding="utf-8", newline="") as archivo:
        pedidos = csv.DictReader(archivo)
        for numero, pedido in enumerate(pedidos, start=1):
            codigo = pedido["id_pedido"]
            if codigo in vistos:
                print(f"Duplicado en registro {numero}: {codigo}")
            else:
                vistos.add(codigo)


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    reportar_duplicados(raiz / "datos" / "pedidos.csv")
