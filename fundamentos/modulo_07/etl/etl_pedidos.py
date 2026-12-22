"""ETL reproducible para pedidos ficticios. Colab usa SQLite; Compose, PostgreSQL."""
import argparse
import csv
import json
import os
import re
import sqlite3
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAMPOS = ["id_pedido", "fecha", "importe"]
DDL = """
CREATE TABLE IF NOT EXISTS pedidos (
    id_pedido TEXT PRIMARY KEY,
    fecha TEXT NOT NULL,
    centavos BIGINT NOT NULL CHECK (centavos > 0)
)
"""

def transformar(fila):
    if None in fila or any(fila[campo] is None for campo in CAMPOS):
        raise ValueError("columnas_incorrectas")
    clave, fecha, importe = (fila[campo].strip() for campo in CAMPOS)
    clave = clave.upper()
    if not re.fullmatch(r"P[0-9]{3,12}", clave):
        raise ValueError("id_invalido")
    try:
        if date.fromisoformat(fecha).isoformat() != fecha:
            raise ValueError()
    except ValueError:
        raise ValueError("fecha_invalida") from None
    if not re.fullmatch(r"[0-9]{1,12}(?:[.,][0-9]{1,2})?", importe):
        raise ValueError("importe_invalido")
    entero, _, decimal = importe.replace(",", ".").partition(".")
    centavos = 100 * int(entero) + int(decimal.ljust(2, "0"))
    if centavos == 0:
        raise ValueError("importe_invalido")
    return clave, fecha, centavos

def leer(flujo):
    lector = csv.DictReader(flujo, strict=True)
    if lector.fieldnames != CAMPOS:
        raise ValueError("Cabecera esperada: id_pedido,fecha,importe")
    return [(lector.line_num, fila) for fila in lector]

def cargar(conexion, filas, marca):
    """El llamador abre una transacción; cualquier fallo de BD revierte el lote."""
    resultado = dict(leidas=0, insertadas=0, repetidas=0, rechazadas=[])
    conexion.execute(DDL)
    valores = ", ".join([marca] * 3)
    for linea, fila in filas:
        resultado["leidas"] += 1
        try:
            pedido = transformar(fila)
        except ValueError as error:
            resultado["rechazadas"].append({"linea": linea, "motivo": str(error)})
            continue
        nueva = conexion.execute(
            f"""INSERT INTO pedidos (id_pedido, fecha, centavos) VALUES ({valores})
                ON CONFLICT (id_pedido) DO NOTHING RETURNING id_pedido""",
            pedido,
        ).fetchone()
        if nueva is not None:
            resultado["insertadas"] += 1
            continue
        existente = conexion.execute(
            f"SELECT fecha, centavos FROM pedidos WHERE id_pedido = {marca}",
            (pedido[0],),
        ).fetchone()
        if existente == pedido[1:]:
            resultado["repetidas"] += 1
        else:
            resultado["rechazadas"].append({"linea": linea, "motivo": "conflicto_id"})
    return resultado

def resumen(conexion):
    filas, centavos = conexion.execute(
        "SELECT COUNT(id_pedido), COALESCE(SUM(centavos), 0) FROM pedidos"
    ).fetchone()
    return {"pedidos": filas, "centavos": int(centavos)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=ROOT / "datos" / "pedidos.csv")
    destino = parser.add_mutually_exclusive_group(required=True)
    destino.add_argument("--postgres", action="store_true")
    destino.add_argument("--sqlite", type=Path, metavar="ARCHIVO")
    args = parser.parse_args()
    with args.csv.open(encoding="utf-8-sig", newline="") as flujo:
        filas = leer(flujo)
    if args.postgres:
        import psycopg
        conexion = psycopg.connect(
            host=os.environ["PGHOST"], dbname=os.environ["PGDATABASE"],
            user=os.environ["PGUSER"], password=os.environ["PGPASSWORD"],
            connect_timeout=10,
        )
        marca = "%s"
    else:
        conexion = sqlite3.connect(args.sqlite)
        marca = "?"
    try:
        with conexion:
            resultado = cargar(conexion, filas, marca)
            resultado["destino"] = resumen(conexion)
    finally:
        conexion.close()
    print(json.dumps(resultado, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
