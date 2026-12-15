"""Ejercicios del módulo 06: Bases de datos, relaciones y concurrencia. Datos ficticios."""

import sqlite3


def construir_biblioteca(db):
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE lectores(id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
        CREATE TABLE libros(id INTEGER PRIMARY KEY, titulo TEXT NOT NULL);
        CREATE TABLE prestamos(
            id INTEGER PRIMARY KEY, lector INTEGER NOT NULL REFERENCES lectores(id),
            libro INTEGER NOT NULL REFERENCES libros(id), fecha TEXT NOT NULL,
            devuelto INTEGER NOT NULL CHECK(devuelto IN (0,1))
        );
        INSERT INTO lectores VALUES (1, 'María'), (2, 'Carlos');
        INSERT INTO libros VALUES (1, 'Libro A'), (2, 'Libro B'), (3, 'Libro C');
        INSERT INTO prestamos VALUES
          (1,1,1,'2026-01-10',0), (2,1,2,'2026-01-05',1),
          (3,1,3,'2026-01-12',0), (4,2,2,'2026-01-08',1);
    """)


def descontar(db, id_producto):
    with db:
        cambio = db.execute(
            "UPDATE stock SET unidades = unidades - 1 WHERE id = ? AND unidades > 0",
            (id_producto,))
        return cambio.rowcount == 1


def main():
    with sqlite3.connect(":memory:") as db:
        construir_biblioteca(db)
        activos = db.execute("""
            SELECT l.titulo FROM prestamos p JOIN libros l ON l.id = p.libro
            WHERE p.lector = ? AND p.devuelto = 0 ORDER BY p.fecha
        """, (1,)).fetchall()
        assert activos == [("Libro A",), ("Libro C",)]
        assert db.execute("SELECT COUNT(*) FROM prestamos WHERE libro = 2").fetchone() == (2,)
        stock_sin_proteger = 1
        autorizaciones = [stock_sin_proteger > 0, stock_sin_proteger > 0]
        assert (sum(autorizaciones), stock_sin_proteger - sum(autorizaciones)) == (2, -1)

        db.executescript("CREATE TABLE stock(id INTEGER PRIMARY KEY, unidades INTEGER CHECK(unidades >= 0));"
                         "INSERT INTO stock VALUES (1, 1);")
        ventas = [descontar(db, 1), descontar(db, 1)]
        assert ventas == [True, False]
        assert db.execute("SELECT unidades FROM stock WHERE id = 1").fetchone() == (0,)
        print("Préstamos activos:", activos, "| Ventas autorizadas:", ventas)


if __name__ == "__main__":
    main()
