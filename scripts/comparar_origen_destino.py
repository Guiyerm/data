"""Compara códigos ficticios de pedidos entre origen y destino."""

from collections import Counter


def comparar_pedidos(origen, destino):
    ids_origen = set(origen)
    ids_destino = set(destino)
    cantidades_destino = Counter(destino)
    return {
        "filas_origen": len(origen),
        "filas_destino": len(destino),
        "faltantes_en_destino": sorted(ids_origen - ids_destino),
        "solo_en_destino": sorted(ids_destino - ids_origen),
        # Guardamos las apariciones extra; dos filas del mismo ID son una copia extra.
        "filas_extra_por_codigo_repetido": {
            codigo: cantidad - 1
            for codigo, cantidad in sorted(cantidades_destino.items())
            if cantidad > 1
        },
    }


if __name__ == "__main__":
    origen = ["P001", "P002", "P003"]

    casos = {
        "Mismo conteo, con repetición": ["P001", "P002", "P002"],
        "Mismo conteo, con un código inesperado": ["P001", "P002", "P004"],
        "Carga correcta": ["P003", "P001", "P002"],
    }

    for nombre, destino in casos.items():
        reporte = comparar_pedidos(origen, destino)
        print(nombre)
        for campo, valor in reporte.items():
            print(f"  {campo}: {valor}")

    reporte = comparar_pedidos(origen, casos["Mismo conteo, con repetición"])
    assert reporte == {
        "filas_origen": 3,
        "filas_destino": 3,
        "faltantes_en_destino": ["P003"],
        "solo_en_destino": [],
        "filas_extra_por_codigo_repetido": {"P002": 1},
    }
    inesperado = comparar_pedidos(origen, casos["Mismo conteo, con un código inesperado"])
    assert inesperado["faltantes_en_destino"] == ["P003"]
    assert inesperado["solo_en_destino"] == ["P004"]
    correcto = comparar_pedidos(origen, casos["Carga correcta"])
    assert correcto["faltantes_en_destino"] == correcto["solo_en_destino"] == []
    assert correcto["filas_extra_por_codigo_repetido"] == {}
