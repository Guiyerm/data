"""Ejercicios del módulo 06: CSV, JSON y JSONL. Datos ficticios."""

import csv
import io
import json
from decimal import Decimal


def total_proveedor(texto):
    lector = csv.DictReader(io.StringIO(texto), delimiter=";")
    total = sum(Decimal(r["precio"].replace(",", ".")) * int(r["cantidad"]) for r in lector)
    return lector.fieldnames, total


def productos_csv(productos):
    salida = io.StringIO()
    writer = csv.writer(salida, lineterminator="\n")
    writer.writerow(["nombre", "precio", "ram_gb", "disco_gb", "tag_principal"])
    for p in productos:
        specs, tags = p.get("specs") or {}, p.get("tags") or []
        writer.writerow([p["nombre"], p["precio"], specs.get("ram"),
                         specs.get("disco"), tags[0] if tags else None])
    return salida.getvalue()


def reporte_jsonl(lineas):
    total, compras, con_importe, monto, usuarios = 0, 0, 0, Decimal(0), set()
    for linea in lineas:
        if not linea.strip():
            continue
        evento = json.loads(linea, parse_float=Decimal)
        total += 1
        if evento.get("usuario") is not None:
            usuarios.add(evento["usuario"])
        if evento["tipo"] == "compra":
            compras += 1
            if evento.get("importe") is not None:
                con_importe += 1
                monto += evento["importe"]
    return total, compras, con_importe, monto, len(usuarios)


def validar_csv(texto):
    reader = csv.reader(io.StringIO(texto))
    cabecera = next(reader, [])
    buenas, errores = [], []
    for numero, fila in enumerate(reader, 2):
        if len(fila) != len(cabecera):
            errores.append((numero, f"columnas: esperadas {len(cabecera)}, tiene {len(fila)}"))
            continue
        if not fila[1].strip():
            errores.append((numero, "nombre vacío"))
            continue
        try:
            int(fila[3])
        except ValueError:
            errores.append((numero, f"edad no numérica: '{fila[3]}'"))
            continue
        buenas.append(fila)
    return buenas, errores


def main():
    texto = "producto;precio;cantidad\nA;45,90;10\nB;12,50;25\nC;8,99;50\nD;15,00;30\n"
    columnas, total = total_proveedor(texto)
    assert columnas == ["producto", "precio", "cantidad"] and total == Decimal("1671.00")
    assert productos_csv([{"nombre": "Accesorio", "precio": 59,
                           "specs": {"ram": None, "disco": 0}, "tags": []}]).splitlines()[-1] == "Accesorio,59,,0,"
    eventos = [{"tipo": "compra", "usuario": u, "importe": v} for u, v in
               zip("abcdb", (50, 120.5, 30, 200, 15.99))]
    eventos += [{"tipo": "compra", "usuario": "e"}, {"tipo": "login", "usuario": "a"},
                {"tipo": "logout", "usuario": "b"}, {"tipo": "login", "usuario": "c"},
                {"tipo": "error", "codigo": 500}]
    stats = reporte_jsonl(map(json.dumps, eventos))
    assert stats == (10, 6, 5, Decimal("416.49"), 5)
    ejemplo = ("id,nombre,email,edad\n1,A,a@example.invalid,28\n2,B,b@example.invalid\n"
               "3,C,c@example.invalid,35,extra\n4,D,d@example.invalid,40\n"
               "5,,e@example.invalid,22\n6,F,f@example.invalid,treinta\n")
    validas, errores = validar_csv(ejemplo)
    assert len(validas) == 2 and len(errores) == 4
    assert errores[-2:] == [(6, "nombre vacío"), (7, "edad no numérica: 'treinta'")]
    print("Total proveedor:", total, "| JSONL:", stats, "| Rechazos CSV:", errores)


if __name__ == "__main__":
    main()
