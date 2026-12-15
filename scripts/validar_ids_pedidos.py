"""Control de IDs vacíos y códigos repetidos. No modifica los datos.

Agregá una fila con código vacío, fecha `2026-01-06` e importe vacío. Antes de ejecutarla, anticipá qué aviso aparecería. Después, ajustá el `assert` a tu ejemplo.
"""

import csv
from io import StringIO


def validar_pedidos(texto_csv):
    vistos = set()
    avisos = []

    for numero, pedido in enumerate(csv.DictReader(StringIO(texto_csv)), start=1):
        codigo = (pedido.get("id_pedido") or "").strip()
        fecha = (pedido.get("fecha") or "").strip()
        importe = (pedido.get("importe") or "").strip()

        if not codigo:
            motivo = "Pedido sin ID" if fecha or importe else "Fila vacía"
            avisos.append((numero, motivo))
            continue

        if codigo in vistos:
            avisos.append((numero, f"Código repetido: {codigo}"))
        else:
            vistos.add(codigo)

    return avisos


if __name__ == "__main__":
    csv_ejemplo = """id_pedido,fecha,importe
   ,,1500
,,
P001,2026-01-05,1000
 P001 ,2026-01-05,1000
"""

    avisos = validar_pedidos(csv_ejemplo)
    for numero, motivo in avisos:
        print(f"Registro {numero}: {motivo}")

    assert avisos == [
        (1, "Pedido sin ID"),
        (2, "Fila vacía"),
        (4, "Código repetido: P001"),
    ]
    # Dos filas sin ID se señalan por separado y no se cuentan como duplicadas.
    assert validar_pedidos("id_pedido,fecha,importe\n,,1500\n,,2000\n") == [
        (1, "Pedido sin ID"),
        (2, "Pedido sin ID"),
    ]
