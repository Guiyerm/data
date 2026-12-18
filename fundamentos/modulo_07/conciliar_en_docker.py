"""Conciliación reproducible de pedidos: compara cantidad y frecuencia por ID."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def leer_pedidos(ruta):
    conteo = Counter()
    sin_id = 0
    with Path(ruta).open(encoding="utf-8-sig", newline="") as entrada:
        filas = csv.DictReader(entrada, strict=True)
        if filas.fieldnames != ["id_pedido"]:
            raise ValueError(f"{ruta}: se espera una sola columna: id_pedido")
        for fila in filas:
            if None in fila or fila["id_pedido"] is None:
                raise ValueError(f"{ruta}, línea {filas.line_num}: fila inválida")
            codigo = fila["id_pedido"].strip()
            if codigo:
                conteo[codigo] += 1
            else:
                sin_id += 1
    return conteo, sin_id


def conciliar(origen, destino):
    esperado, sin_id_origen = leer_pedidos(origen)
    obtenido, sin_id_destino = leer_pedidos(destino)
    total_origen = sum(esperado.values()) + sin_id_origen
    total_destino = sum(obtenido.values()) + sin_id_destino
    return {
        "filas_origen": total_origen,
        "filas_destino": total_destino,
        "totales_iguales": total_origen == total_destino,
        "faltantes": dict(esperado - obtenido),
        "sobrantes": dict(obtenido - esperado),
        "sin_id": {"origen": sin_id_origen, "destino": sin_id_destino},
        "conciliado": esperado == obtenido and sin_id_origen == sin_id_destino == 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origen", type=Path)
    parser.add_argument("destino", type=Path)
    parser.add_argument("--estricto", action="store_true",
                        help="Devuelve código 1 si la conciliación no cierra")
    args = parser.parse_args()

    try:
        reporte = conciliar(args.origen, args.destino)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Error al leer el lote: {error}\n")

    print(json.dumps(reporte, ensure_ascii=False, sort_keys=True, indent=2))
    return int(args.estricto and not reporte["conciliado"])


if __name__ == "__main__":
    raise SystemExit(main())
