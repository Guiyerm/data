import sqlite3
import unittest
from io import StringIO
from pathlib import Path

from etl_pedidos import cargar, leer, resumen

CSV = Path(__file__).parent / "datos" / "pedidos.csv"

class TestETL(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_lote_y_reejecucion(self):
        with CSV.open(encoding="utf-8", newline="") as consulta:
            filas = leer(consulta)
        with self.db:
            primera = cargar(self.db, filas, "?")
            segunda = cargar(self.db, filas, "?")
        self.assertEqual((primera["leidas"], primera["insertadas"], primera["repetidas"]), (8, 3, 1))
        self.assertEqual([x["motivo"] for x in primera["rechazadas"]],
                         ["conflicto_id", "fecha_invalida", "id_invalido", "importe_invalido"])
        self.assertEqual((segunda["insertadas"], segunda["repetidas"]), (0, 4))
        self.assertEqual(primera["rechazadas"], segunda["rechazadas"])
        self.assertEqual(resumen(self.db), {"pedidos": 3, "centavos": 20000})
        self.assertEqual(self.db.execute(
            "SELECT centavos FROM pedidos WHERE id_pedido = ?", ("P001",)
        ).fetchone(), (10050,))

    def test_cabecera_incorrecta(self):
        with self.assertRaisesRegex(ValueError, "Cabecera"):
            leer(StringIO("fecha,id_pedido,importe\n"))

    def test_columnas_incorrectas(self):
        filas = leer(StringIO("id_pedido,fecha,importe\nP001,2026-12-21\nP002,2026-12-21,12,x\n"))
        with self.db:
            informe = cargar(self.db, filas, "?")
        self.assertEqual([x["motivo"] for x in informe["rechazadas"]],
                         ["columnas_incorrectas", "columnas_incorrectas"])

    def test_error_de_bd_revierte_lote(self):
        self.db.execute("CREATE TABLE control (id INTEGER)")
        self.db.execute("INSERT INTO control VALUES (1)")
        self.db.commit()
        with self.db:
            cargar(self.db, [], "?")
            self.db.execute("""
                CREATE TRIGGER bloquear_p002 BEFORE INSERT ON pedidos
                WHEN NEW.id_pedido = 'P002' BEGIN SELECT RAISE(ABORT, 'simulado'); END
            """)
        filas = leer(StringIO("id_pedido,fecha,importe\nP001,2026-12-21,5\nP002,2026-12-21,7\n"))
        with self.assertRaises(sqlite3.IntegrityError), self.db:
            cargar(self.db, filas, "?")
        self.assertEqual(resumen(self.db)["pedidos"], 0)

if __name__ == "__main__":
    unittest.main()
