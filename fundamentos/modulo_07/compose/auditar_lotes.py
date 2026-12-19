"""Comprueba la conexión y guarda una auditoría idempotente por identificador de lote."""

import argparse
import json
import os
import sqlite3
from contextlib import closing

COLUMNAS = ("lote_id", "filas_origen", "filas_destino", "faltantes", "sobrantes")


def conectar(ruta_sqlite=None):
    if ruta_sqlite is not None:
        return sqlite3.connect(ruta_sqlite), "?"
    import psycopg

    return psycopg.connect(
        host=os.getenv("PGHOST", "db"),
        port=5432,
        dbname=os.environ["PGDATABASE"],
        user=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
        connect_timeout=5,
    ), "%s"


def comprobar(db):
    return db.execute("SELECT 1").fetchone()[0]


def crear_tabla(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS auditoria_pedidos (
            lote_id TEXT PRIMARY KEY NOT NULL,
            filas_origen INTEGER NOT NULL CHECK (filas_origen >= 0),
            filas_destino INTEGER NOT NULL CHECK (filas_destino >= 0),
            faltantes INTEGER NOT NULL CHECK (faltantes BETWEEN 0 AND filas_origen),
            sobrantes INTEGER NOT NULL CHECK (sobrantes BETWEEN 0 AND filas_destino),
            CHECK (filas_origen - faltantes = filas_destino - sobrantes)
        )
    """)


def guardar(db, marcador, lote_id, filas_origen, filas_destino, faltantes, sobrantes):
    lote_id = lote_id.strip()
    if not lote_id:
        raise ValueError("El identificador de lote no puede estar vacío")
    medidas = (filas_origen, filas_destino, faltantes, sobrantes)
    if (min(medidas) < 0 or faltantes > filas_origen or sobrantes > filas_destino
            or filas_origen - faltantes != filas_destino - sobrantes):
        raise ValueError("Los totales y diferencias del lote no son coherentes")

    crear_tabla(db)
    parametros = ", ".join([marcador] * 5)
    cursor = db.execute(
        f"""INSERT INTO auditoria_pedidos
            (lote_id, filas_origen, filas_destino, faltantes, sobrantes)
            VALUES ({parametros})
            ON CONFLICT (lote_id) DO NOTHING""",
        (lote_id, *medidas),
    )
    nuevo = cursor.rowcount == 1
    existente = db.execute(
        f"""SELECT filas_origen, filas_destino, faltantes, sobrantes
            FROM auditoria_pedidos WHERE lote_id = {marcador}""",
        (lote_id,),
    ).fetchone()
    if existente != medidas:
        raise ValueError(f"El lote {lote_id} ya existe con otros valores")
    return nuevo


def listar(db):
    crear_tabla(db)
    filas = db.execute("""
        SELECT lote_id, filas_origen, filas_destino, faltantes, sobrantes
        FROM auditoria_pedidos
        ORDER BY lote_id
    """).fetchall()
    return [dict(zip(COLUMNAS, fila)) for fila in filas]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sqlite", metavar="ARCHIVO", help="Variante para Colab o prueba local")
    operaciones = parser.add_subparsers(dest="operacion", required=True)
    operaciones.add_parser("comprobar")
    operaciones.add_parser("listar")
    comando = operaciones.add_parser("guardar")
    comando.add_argument("lote_id")
    for campo in COLUMNAS[1:]:
        comando.add_argument(campo, type=int)
    args = parser.parse_args()
    try:
        db, marcador = conectar(args.sqlite)
        with closing(db):
            if args.operacion == "comprobar":
                salida = {"conexion": "ok", "resultado": comprobar(db)}
            elif args.operacion == "listar":
                salida = listar(db)
            else:
                datos = [getattr(args, c) for c in COLUMNAS]
                salida = {"lote_id": args.lote_id.strip(), "insertado": guardar(db, marcador, *datos)}
            db.commit()
        print(json.dumps(salida, ensure_ascii=False))
    except ValueError as exc:
        parser.exit(2, f"Error de auditoría: {exc}\n")


if __name__ == "__main__":
    main()
