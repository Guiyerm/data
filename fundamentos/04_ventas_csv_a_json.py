"""Python: ventas CSV a JSON. Implementación propia de una práctica de BigDataStack."""

import csv
import json
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from tempfile import TemporaryDirectory


CAMPOS = ("fecha", "producto", "categoria", "cantidad", "precio_unitario", "cliente")


def moneda(valor):
    return str(valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def procesar_ventas(entrada, carpeta_salida):
    categorias, clientes, productos = defaultdict(Decimal), defaultdict(Decimal), defaultdict(set)
    errores = []
    leidas, validas = 0, 0
    with entrada.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if not set(CAMPOS).issubset(lector.fieldnames or []):
            raise ValueError("Faltan encabezados obligatorios")
        for numero, venta in enumerate(lector, 1):
            leidas += 1
            datos = {campo: (venta.get(campo) or "").strip() for campo in CAMPOS}
            fallas = [f"{campo}: vacío" for campo, valor in datos.items() if not valor]
            if datos["fecha"]:
                try:
                    if date.fromisoformat(datos["fecha"]).isoformat() != datos["fecha"]:
                        raise ValueError
                except ValueError:
                    fallas.append("fecha: se espera AAAA-MM-DD")
            cantidad, precio = None, None
            if datos["cantidad"]:
                try:
                    cantidad = int(datos["cantidad"])
                    if cantidad <= 0:
                        raise ValueError
                except ValueError:
                    fallas.append("cantidad: entero positivo")
            if datos["precio_unitario"]:
                try:
                    precio = Decimal(datos["precio_unitario"])
                    if not precio.is_finite() or precio < 0:
                        raise ValueError
                except (InvalidOperation, ValueError):
                    fallas.append("precio_unitario: decimal válido no negativo")
            if fallas:
                errores.append({"registro": numero, "motivos": fallas})
                continue
            validas += 1
            total = cantidad * precio
            categoria = datos["categoria"].casefold()
            categorias[categoria] += total
            productos[categoria].add(datos["producto"].casefold())
            clientes[datos["cliente"]] += total

    general = sum(categorias.values(), Decimal(0))
    reporte = {
        "filas_leidas": leidas,
        "filas_validas": validas,
        "filas_rechazadas": len(errores),
        "total": moneda(general),
        "total_electronica": moneda(categorias.get("electrónica", Decimal(0))),
        "categorias": {cat: {"productos_distintos": len(productos[cat]),
                            "total": moneda(valor),
                            "porcentaje": moneda(valor * 100 / general if general else Decimal(0))}
                       for cat, valor in sorted(categorias.items())},
        "ranking_clientes": [{"cliente": cliente, "total": moneda(valor)}
                            for cliente, valor in sorted(clientes.items(),
                                                         key=lambda item: (-item[1], item[0]))],
    }
    assert leidas == validas + len(errores)
    carpeta_salida.mkdir(parents=True, exist_ok=True)
    for nombre, datos in [("resumen_dia.json", reporte), ("errores_dia.json", errores)]:
        (carpeta_salida / nombre).write_text(
            json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return reporte, errores


def demostrar_practica():
    def demostrar():
        csv_demo = (
            "fecha,producto,categoria,cantidad,precio_unitario,cliente\n"
            "2026-01-05,Cable,electrónica,2,12.50,C001\n"
            "2026-01-05,Cuaderno,librería,2,5.00,C002\n"
            "2026-01-05,Cable,electrónica,1,12.50,C001\n"
            "2026-02-30,,electrónica,z,NaN,C003\n"
            "2026-01-05,Agenda,librería,1,7.50,C003\n"
        )
        with TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            entrada = raiz / "ventas.csv"
            entrada.write_text(csv_demo, encoding="utf-8")
            reporte, errores = procesar_ventas(entrada, raiz / "salida")
            assert reporte["total"] == "55.00" and reporte["total_electronica"] == "37.50"
            assert reporte["ranking_clientes"][0] == {"cliente": "C001", "total": "37.50"}
            assert reporte["categorias"]["electrónica"]["productos_distintos"] == 1
            assert errores[0]["registro"] == 4 and len(errores[0]["motivos"]) == 4
            assert json.loads((raiz / "salida" / "resumen_dia.json").read_text(encoding="utf-8")) == reporte
            print(json.dumps(reporte, ensure_ascii=False, indent=2))
            print("Rechazos:", errores)


    demostrar()


if __name__ == "__main__":
    demostrar_practica()
