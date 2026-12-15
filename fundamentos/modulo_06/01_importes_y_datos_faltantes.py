def resumir_importes(importes):
    informados = [importe for importe in importes if importe is not None]
    pendientes = len(importes) - len(informados)
    total_conocido = sum(informados)
    return {
        "filas": len(importes),
        "informados": len(informados),
        "pendientes": pendientes,
        "total_conocido": total_conocido,
        "promedio_conocido": total_conocido / len(informados) if informados else None,
        "estado": "sin datos" if not importes else ("revisar" if pendientes else "ok"),
    }


def main():
    reporte = resumir_importes([1000, 0, None])
    for clave, valor in reporte.items():
        print(f"{clave}: {valor}")
    assert reporte == {
        "filas": 3, "informados": 2, "pendientes": 1,
        "total_conocido": 1000, "promedio_conocido": 500.0, "estado": "revisar",
    }
    assert resumir_importes([None])["promedio_conocido"] is None
    assert resumir_importes([0])["promedio_conocido"] == 0
    assert resumir_importes([])["estado"] == "sin datos"


if __name__ == "__main__":
    main()
