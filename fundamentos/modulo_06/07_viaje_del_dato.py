"""Ejercicios del módulo 06: Deduplicación, ETL y zonas de datos. Datos ficticios."""

import json
import math
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory


def deduplicar_primera(filas):
    por_id = {}
    for fila in filas:
        por_id.setdefault(fila["id"], fila)
    return list(por_id.values())


def reservas_del_dia(filas, fecha):
    validas, rechazos = [], []
    for fila in filas:
        if fila["fecha"] != fecha:
            continue
        personas = fila["personas"]
        if not fila["nombre"].strip() or personas <= 0:
            rechazos.append(fila)
            continue
        mesa = "pequeña" if personas <= 2 else "mediana" if personas <= 4 else "grande"
        validas.append({**fila, "mesa": mesa})
    return sorted(validas, key=lambda r: r["hora"]), rechazos


def zonas_sensores(raiz, lecturas):
    def guardar(zona, contenido):
        archivo = raiz / zona / "sensores.json"
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_text(json.dumps(contenido, ensure_ascii=False), encoding="utf-8")
        return archivo
    guardar("raw", lecturas)
    validas, descartadas = [], []
    por_sensor = defaultdict(list)
    for fila in lecturas:
        temp = fila.get("temp")
        if temp is None or not -40 <= temp <= 60:
            descartadas.append(fila)
            continue
        validas.append(fila)
        por_sensor[fila["sensor"]].append(temp)
    guardar("procesado", {"validas": validas, "descartadas": descartadas})
    archivo = guardar("final", {k: round(sum(xs)/len(xs), 2) for k, xs in por_sensor.items()})
    return json.loads(archivo.read_text(encoding="utf-8")), len(validas), len(descartadas)


def validar_productos(filas):
    validas, errores = [], []
    for fila in filas:
        try:
            if not fila["nombre"].strip():
                raise ValueError("nombre vacío")
            precio = float(fila["precio"])
            if not math.isfinite(precio) or precio <= 0:
                raise ValueError(f"precio inválido: {precio}")
            stock = int(fila["stock"])
            if stock < 0:
                raise ValueError(f"stock negativo: {stock}")
        except (ValueError, KeyError, TypeError) as error:
            errores.append((fila.get("sku"), str(error)))
            continue
        validas.append({**fila, "precio": precio, "stock": stock})
    return validas, errores


def main():
    ids = (101, 102, 101, 103, 102, 104, 105)
    filas = [dict(id=i, llegada=j) for j, i in enumerate(ids)]
    unicas = deduplicar_primera(filas)
    assert [x["id"] for x in unicas] == [101, 102, 103, 104, 105] and unicas[0]["llegada"] == 0

    hoy = "2026-01-15"
    reservas = [dict(nombre=n, personas=p, hora=h, fecha=f) for n, p, h, f in [
        ("A", 4, "20:00", hoy), ("B", 2, "21:30", hoy), ("C", 6, "20:30", "2026-01-16"),
        ("", 3, "22:00", hoy), ("D", -1, "21:00", hoy), ("E", 7, "21:15", hoy)]]
    mesas, invalidas = reservas_del_dia(reservas, hoy)
    assert [r["mesa"] for r in mesas] == ["mediana", "grande", "pequeña"] and len(invalidas) == 2

    lecturas = [dict(sensor=s, temp=t) for s, t in [("A1", 22.5), ("B2", None),
                ("A1", 22.8), ("B2", 23.2), ("A1", 999), ("A1", 22.4)]]
    with TemporaryDirectory() as carpeta:
        reporte, validas, descartadas = zonas_sensores(Path(carpeta), lecturas)
        assert (reporte, validas, descartadas) == ({"A1": 22.57, "B2": 23.2}, 4, 2)

    productos = [dict(sku=i, nombre=n, precio=p, stock=s) for i, (n, p, s) in enumerate([
        ("A", "1299.99", "50"), ("B", "inválido", "200"), ("", "59.99", "100"),
        ("D", "449.00", "-5"), ("E", "89.90", "0"), ("F", "0", "300")], 1)]
    aceptados, errores = validar_productos(productos)
    assert len(aceptados) == 2 and len(errores) == 4
    assert (4, "stock negativo: -5") in errores and (6, "precio inválido: 0.0") in errores
    print("Pedidos únicos:", len(unicas), "| Mesas:", len(mesas), "| Sensores:", reporte,
          "| Rechazos de productos:", errores)


if __name__ == "__main__":
    main()
