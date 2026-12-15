"""Conciliación de filas y pedidos únicos con un CSV ficticio."""

import csv
from io import StringIO


def diferencia(filas_leidas, filas_con_id, filas_sin_id):
    return filas_leidas - filas_con_id - filas_sin_id


def conciliar_pedidos(texto_csv):
    leidas = 0
    sin_id = []
    repetidas = []
    ids_vistos = set()

    for numero, pedido in enumerate(csv.DictReader(StringIO(texto_csv)), start=1):
        leidas += 1
        codigo = (pedido.get("id_pedido") or "").strip()
        if not codigo:
            sin_id.append(numero)
            continue
        if codigo in ids_vistos:
            repetidas.append(numero)
        else:
            ids_vistos.add(codigo)

    con_id = len(ids_vistos) + len(repetidas)
    return {
        "filas_leidas": leidas,
        "filas_con_id": con_id,
        "filas_sin_id": len(sin_id),
        "pedidos_unicos": len(ids_vistos),
        "filas_repetidas": len(repetidas),
        "diferencia": diferencia(leidas, con_id, len(sin_id)),
        "registros_sin_id": sin_id,
        "registros_repetidos": repetidas,
    }


if __name__ == "__main__":
    # Diez registros ficticios. Las dos líneas con un ID vacío tienen importe.
    ids = ["P001", "P002", "", "P003", "P001", "P004", "", "P005", "P006", "P001"]
    texto_csv = "id_pedido,importe\n" + "".join(f"{codigo},1000\n" for codigo in ids)
    reporte = conciliar_pedidos(texto_csv)

    for campo, valor in reporte.items():
        print(f"{campo}: {valor}")

    assert reporte == {
        "filas_leidas": 10,
        "filas_con_id": 8,
        "filas_sin_id": 2,
        "pedidos_unicos": 6,
        "filas_repetidas": 2,
        "diferencia": 0,
        "registros_sin_id": [3, 7],
        "registros_repetidos": [5, 10],
    }
    assert diferencia(10, 7, 2) == 1
