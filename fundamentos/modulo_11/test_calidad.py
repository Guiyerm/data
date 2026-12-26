"""Tests autónomos, ejecutables con unittest o pytest."""
import unittest
from datetime import timedelta
from practica_calidad import (
    CORTE, FECHA, pedido, lote_limpio, lote_sucio, validar_contrato,
    validar_reglas, separar_lote, perfil_calidad, conciliar, fresca,
    validar_manifiesto, minimizar, puerta_calidad, alerta, base_practica, publicar,
)

def manifiesto():
    return {"cantidad": 3, "totales": {"ARS": 38000}, "captura": CORTE,
            "ids": ["P101", "P102", "P103"]}

class TestCalidad(unittest.TestCase):
    def test_contrato_correcto(self):
        self.assertEqual(validar_contrato(pedido("P101", 100)), [])

    def test_estructura_no_objeto(self):
        self.assertEqual(validar_contrato("no es un objeto"), ["estructura_no_objeto"])

    def test_campos_faltantes(self):
        fila = pedido("P101", 100)
        del fila["moneda"]
        self.assertIn("faltan_campos", validar_contrato(fila))

    def test_campos_extra(self):
        self.assertIn("campos_inesperados", validar_contrato(pedido("P101", 100, otro="x")))

    def test_nulos_y_vacios(self):
        for valor in (None, "", "   "):
            with self.subTest(valor=valor):
                self.assertIn("nulo_o_vacio:estado", validar_contrato(pedido("P101", 100, estado=valor)))

    def test_tipo_exactamente_entero(self):
        for valor in (True, 100.0, "100"):
            with self.subTest(valor=valor):
                self.assertIn("tipo_invalido:importe_centavos", validar_contrato(pedido("P101", valor)))

    def test_importe_limites(self):
        for valor in (-1, 0, 100_000_001):
            with self.subTest(valor=valor):
                self.assertIn("importe_fuera_rango", validar_reglas(pedido("P101", valor)))
        self.assertEqual(validar_reglas(pedido("P101", 1)), [])

    def test_dominio_moneda_estado(self):
        self.assertEqual(set(validar_reglas(pedido("P101", 100, moneda="EUR", estado="X"))),
                         {"moneda_invalida", "estado_invalido"})

    def test_fechas(self):
        self.assertIn("fecha_invalida", validar_reglas(pedido("P101", 100, fecha="2026-02-30")))
        self.assertIn("fecha_fuera_lote", validar_reglas(pedido("P101", 100, fecha="2026-12-25")))

    def test_formato_id_y_email(self):
        self.assertEqual(set(validar_reglas(pedido("INVALIDO", 100, email_cliente="no-email"))),
                         {"id_invalido", "email_formato"})

    def test_duplicado_rechaza_ambos(self):
        validas, rechazos = separar_lote([pedido("P101", 100), pedido("P101", 101)])
        self.assertEqual(validas, [])
        self.assertEqual([r["motivos"] for r in rechazos], [["clave_duplicada"], ["clave_duplicada"]])

    def test_duplicado_exacto_tambien_rechazado(self):
        validas, rechazos = separar_lote([pedido("P101", 100)] * 2)
        self.assertEqual((len(validas), len(rechazos)), (0, 2))

    def test_cuarentena_no_guarda_datos_crudos(self):
        _, rechazos = separar_lote([pedido("P101", -1)])
        self.assertEqual(set(rechazos[0]), {"fila", "motivos"})

    def test_conservacion_conteo(self):
        perfil = perfil_calidad(lote_sucio())
        self.assertEqual((perfil["recibidas"], perfil["validas"], perfil["rechazadas"]), (10, 3, 7))
        self.assertEqual(perfil["validas"] + perfil["rechazadas"], perfil["recibidas"])
        self.assertEqual(perfil["tasa_validas_pct"], 30)

    def test_lote_vacio_no_inventa_tasa(self):
        self.assertIsNone(perfil_calidad([])["tasa_validas_pct"])

    def test_conciliacion(self):
        o, d = lote_limpio(), [pedido("P101", 12000), pedido("P102", 9000), pedido("P999", 100)]
        self.assertEqual(conciliar(o, d),
                         {"faltantes_destino":["P103"], "solo_destino":["P999"],
                          "diferentes":["P102"], "coincidentes":1})

    def test_conciliacion_ambigua(self):
        with self.assertRaises(ValueError):
            conciliar([pedido("P101", 100)] * 2, [])

    def test_frescura(self):
        self.assertTrue(fresca(CORTE-timedelta(hours=24), CORTE))
        self.assertFalse(fresca(CORTE-timedelta(hours=25), CORTE))
        self.assertFalse(fresca(CORTE+timedelta(seconds=1), CORTE))

    def test_frescura_sin_zona(self):
        with self.assertRaises(ValueError):
            fresca(CORTE.replace(tzinfo=None), CORTE)

    def test_manifiesto_por_moneda_y_claves(self):
        self.assertTrue(validar_manifiesto(lote_limpio(), manifiesto()))
        modificado = lote_limpio()
        modificado[0]["moneda"] = "USD"
        self.assertFalse(validar_manifiesto(modificado, manifiesto()))
        modificado = lote_limpio()
        modificado[0]["id_pedido"] = "P999"
        self.assertFalse(validar_manifiesto(modificado, manifiesto()))

    def test_pseudonimo(self):
        a = minimizar(pedido("P101", 100), b"a"*32)
        b = minimizar(pedido("P101", 100, email_cliente="CLIENTE@example.invalid"), b"a"*32)
        c = minimizar(pedido("P101", 100), b"b"*32)
        self.assertNotIn("email_cliente", a)
        self.assertEqual(a["cliente_token"], b["cliente_token"])
        self.assertNotEqual(a["cliente_token"], c["cliente_token"])

    def test_secreto_corto_rechazado(self):
        with self.assertRaises(ValueError):
            minimizar(pedido("P101", 100), b"corto")

    def test_gate_lote_limpio(self):
        _, _, motivos = puerta_calidad(lote_limpio(), manifiesto())
        self.assertEqual(motivos, [])

    def test_gate_manifiesto_incorrecto_y_frescura(self):
        m = manifiesto()
        m["totales"] = {"ARS": 1}
        m["captura"] = CORTE - timedelta(days=2)
        _, _, motivos = puerta_calidad(lote_limpio(), m)
        self.assertEqual(set(motivos), {"datos_fuera_ventana", "manifiesto_no_conciliado"})

    def test_alertas_sin_filas(self):
        reporte = alerta("L01", 10, 7, ["reglas_incumplidas"])
        self.assertEqual(reporte["estado"], "BLOQUEADO")
        self.assertEqual(set(reporte), {"lote", "estado", "recibidas", "rechazadas", "motivos"})

    def test_publicacion_y_reproceso(self):
        con = base_practica()
        try:
            primera = publicar(con, lote_limpio(), manifiesto(), b"a"*32)
            segunda = publicar(con, lote_limpio(), manifiesto(), b"a"*32)
            self.assertEqual((primera["cambios"], segunda["cambios"]), (3, 0))
            self.assertEqual(con.execute("SELECT COUNT(*) FROM datamart").fetchone()[0], 3)
        finally:
            con.close()

    def test_gate_bloquea_sin_alterar_stock(self):
        con = base_practica()
        try:
            publicar(con, lote_limpio(), manifiesto(), b"a"*32)
            antes = con.execute("SELECT * FROM datamart ORDER BY id_pedido").fetchall()
            r = publicar(con, lote_sucio(), manifiesto(), b"a"*32)
            self.assertEqual((r["estado"], r["cambios"]), ("BLOQUEADO", 0))
            self.assertEqual(antes, con.execute("SELECT * FROM datamart ORDER BY id_pedido").fetchall())
        finally:
            con.close()

    def test_rollback_conflicto_pk_otra_fecha(self):
        con = base_practica()
        try:
            publicar(con, lote_limpio(), manifiesto(), b"a"*32)
            con.execute("INSERT INTO datamart VALUES (?,?,?,?,?,?)",
                        ("P099", "2026-12-23", 100, "ARS", "PAGADO", "token"))
            con.commit()
            antes = con.execute("SELECT * FROM datamart ORDER BY id_pedido").fetchall()
            filas = lote_limpio()
            filas[0]["id_pedido"] = "P099"
            m = manifiesto()
            m["ids"] = ["P099","P102","P103"]
            r = publicar(con, filas, m, b"a"*32)
            self.assertEqual(r["motivos"], ["error_integridad_destino"])
            self.assertEqual(antes, con.execute("SELECT * FROM datamart ORDER BY id_pedido").fetchall())
        finally:
            con.close()

if __name__ == "__main__":
    unittest.main()
