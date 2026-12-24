"""SQL analítico avanzado: prácticas ficticias reproducibles."""
import duckdb
import json
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

ESQUEMA = "CREATE OR REPLACE TABLE historial (\n id_pedido VARCHAR, fecha_proceso DATE, centavos BIGINT, version INTEGER,\n PRIMARY KEY (id_pedido, version)\n);\nINSERT INTO historial VALUES\n ('P001','2026-12-21',10050,1),('P001','2026-12-22',10050,2),\n ('P001','2026-12-23',11500,3),('P001','2026-12-24',11500,4),\n ('P002','2026-12-21',2525,1),('P002','2026-12-23',3000,2),\n ('P004','2026-12-21',7425,1),('P004','2026-12-22',7425,2),('P004','2026-12-24',8000,3),\n ('P009','2026-12-24',1000,1),('P009','2026-12-24',1200,2);\nCREATE OR REPLACE TABLE ventas (\n id_venta VARCHAR, segmento VARCHAR, centavos BIGINT\n);\nINSERT INTO ventas VALUES ('V01','A',100),('V02','A',100),('V03','A',80),('V04','B',200),('V05','B',150);\nCREATE OR REPLACE TABLE mediciones (dia DATE, centavos BIGINT);\nINSERT INTO mediciones VALUES ('2026-12-21',100),('2026-12-22',200),('2026-12-24',300);\nCREATE OR REPLACE TABLE actividad (id_evento VARCHAR PRIMARY KEY, id_cliente VARCHAR, fecha DATE);\nINSERT INTO actividad VALUES\n ('E00','C00','2025-12-05'),\n ('E01','C01','2026-01-02'),('E02','C01','2026-01-20'),('E03','C01','2026-02-03'),('E04','C01','2026-03-01'),\n ('E05','C02','2026-01-15'),('E06','C03','2026-01-18'),('E07','C03','2026-03-07'),\n ('E08','C04','2026-02-05'),('E09','C04','2026-03-10'),('E10','C05','2026-02-10'),('E11','C06','2026-03-31'),\n ('E12','C07','2026-04-01');\nCREATE OR REPLACE TABLE escala AS SELECT i AS id, i % 10 AS grupo, i * 100 AS centavos FROM range(100000) t(i);"
LECCIONES = json.loads("[{\"n\":\"01\",\"title\":\"DuckDB avanzado\",\"intro\":\"Lectura por columnas, JSON y series de fechas; se usan archivos temporales, sin servicios externos.\",\"cases\":[{\"name\":\"Generar calendario de cuatro días\",\"sql\":\"SELECT CAST(CAST(dia AS DATE) AS VARCHAR)\\nFROM generate_series(DATE '2026-12-21', DATE '2026-12-24', INTERVAL '1 day') t(dia)\\nORDER BY dia;\",\"expected\":[[\"2026-12-21\"],[\"2026-12-22\"],[\"2026-12-23\"],[\"2026-12-24\"]]},{\"name\":\"Conciliar Parquet y JSON importados\",\"sql\":\"SELECT 'parquet' AS formato, COUNT(*) AS filas, SUM(centavos) AS total FROM hist_parquet\\nUNION ALL SELECT 'json', COUNT(*), SUM(centavos) FROM hist_json ORDER BY formato;\",\"expected\":[[\"json\",11,73675],[\"parquet\",11,73675]]}]},{\"n\":\"02\",\"title\":\"El problema de las funciones ventana\",\"intro\":\"Conservar cada fila y añadir el total por grupo; GROUP BY reduce el detalle.\",\"cases\":[{\"name\":\"Total de segmento sin perder detalle\",\"sql\":\"SELECT id_venta, segmento, centavos, SUM(centavos) OVER (PARTITION BY segmento) AS total_segmento\\nFROM ventas ORDER BY id_venta;\",\"expected\":[[\"V01\",\"A\",100,280],[\"V02\",\"A\",100,280],[\"V03\",\"A\",80,280],[\"V04\",\"B\",200,350],[\"V05\",\"B\",150,350]]},{\"name\":\"Contraste con agregación\",\"sql\":\"SELECT segmento, COUNT(*) AS filas, SUM(centavos) AS total FROM ventas GROUP BY segmento ORDER BY segmento;\",\"expected\":[[\"A\",3,280],[\"B\",2,350]]}]},{\"n\":\"03\",\"title\":\"ROW_NUMBER, RANK y DENSE_RANK\",\"intro\":\"ROW_NUMBER exige desempate reproducible. RANK salta posiciones; DENSE_RANK no. No usar rankings para ocultar conflictos de datos.\",\"cases\":[{\"name\":\"Empates y desempates\",\"sql\":\"SELECT id_venta, ROW_NUMBER() OVER (PARTITION BY segmento ORDER BY centavos DESC,id_venta) AS rn,\\n RANK() OVER (PARTITION BY segmento ORDER BY centavos DESC) AS ranking,\\n DENSE_RANK() OVER (PARTITION BY segmento ORDER BY centavos DESC) AS denso\\nFROM ventas ORDER BY id_venta;\",\"expected\":[[\"V01\",1,1,1],[\"V02\",2,1,1],[\"V03\",3,3,2],[\"V04\",1,1,1],[\"V05\",2,2,2]]},{\"name\":\"Dos posiciones por segmento con empates\",\"sql\":\"WITH puestos AS (\\n SELECT id_venta, segmento, DENSE_RANK() OVER (PARTITION BY segmento ORDER BY centavos DESC) AS puesto\\n FROM ventas\\n)\\nSELECT id_venta, puesto FROM puestos WHERE puesto <= 2 ORDER BY id_venta;\",\"expected\":[[\"V01\",1],[\"V02\",1],[\"V03\",2],[\"V04\",1],[\"V05\",2]]},{\"name\":\"Marcar versiones contradictorias antes de elegir vigente\",\"sql\":\"SELECT id_pedido, CAST(fecha_proceso AS VARCHAR) FROM (SELECT id_pedido, fecha_proceso FROM historial\\nGROUP BY id_pedido, fecha_proceso HAVING MIN(centavos) <> MAX(centavos)) c ORDER BY id_pedido;\",\"expected\":[[\"P009\",\"2026-12-24\"]]},{\"name\":\"Stock vigente sin arbitrar conflictos\",\"sql\":\"WITH conflictos AS (SELECT id_pedido, fecha_proceso FROM historial\\nGROUP BY id_pedido, fecha_proceso HAVING MIN(centavos) <> MAX(centavos)),\\n ordenado AS (\\n SELECT h.id_pedido, h.centavos, h.fecha_proceso,\\n ROW_NUMBER() OVER (PARTITION BY h.id_pedido ORDER BY h.fecha_proceso DESC,h.version DESC) AS rn\\n FROM historial h\\n WHERE NOT EXISTS (SELECT 1 FROM conflictos c WHERE c.id_pedido=h.id_pedido)\\n )\\nSELECT id_pedido,centavos,CAST(fecha_proceso AS VARCHAR) FROM ordenado WHERE rn=1 ORDER BY id_pedido;\",\"expected\":[[\"P001\",11500,\"2026-12-24\"],[\"P002\",3000,\"2026-12-23\"],[\"P004\",8000,\"2026-12-24\"]]}]},{\"n\":\"04\",\"title\":\"LAG y LEAD\",\"intro\":\"Detectar cambios frente a la versión anterior y calcular intervalos de vigencia semiabiertos. La primera versión no tiene antecedente.\",\"cases\":[{\"name\":\"Detección de cambios (sin reaparición ficticia)\",\"sql\":\"SELECT id_pedido, CAST(fecha_proceso AS VARCHAR), centavos FROM (WITH comparativa AS (\\n SELECT id_pedido, fecha_proceso, version, centavos,\\n LAG(centavos) OVER (PARTITION BY id_pedido ORDER BY fecha_proceso,version) AS anterior\\n FROM historial h\\n WHERE NOT EXISTS (SELECT 1 FROM historial x WHERE x.id_pedido=h.id_pedido\\n GROUP BY x.id_pedido,x.fecha_proceso HAVING MIN(x.centavos) <> MAX(x.centavos))\\n)\\nSELECT id_pedido, fecha_proceso, version, centavos FROM comparativa\\nWHERE anterior IS DISTINCT FROM centavos) c ORDER BY id_pedido,fecha_proceso;\",\"expected\":[[\"P001\",\"2026-12-21\",10050],[\"P001\",\"2026-12-23\",11500],[\"P002\",\"2026-12-21\",2525],[\"P002\",\"2026-12-23\",3000],[\"P004\",\"2026-12-21\",7425],[\"P004\",\"2026-12-24\",8000]]},{\"name\":\"Intervalos de vigencia sobre cambios reales\",\"sql\":\"WITH cambios AS (WITH comparativa AS (\\n SELECT id_pedido, fecha_proceso, version, centavos,\\n LAG(centavos) OVER (PARTITION BY id_pedido ORDER BY fecha_proceso,version) AS anterior\\n FROM historial h\\n WHERE NOT EXISTS (SELECT 1 FROM historial x WHERE x.id_pedido=h.id_pedido\\n GROUP BY x.id_pedido,x.fecha_proceso HAVING MIN(x.centavos) <> MAX(x.centavos))\\n)\\nSELECT id_pedido, fecha_proceso, version, centavos FROM comparativa\\nWHERE anterior IS DISTINCT FROM centavos)\\nSELECT id_pedido, CAST(fecha_proceso AS VARCHAR) AS desde,\\n CAST(LEAD(fecha_proceso) OVER (PARTITION BY id_pedido ORDER BY fecha_proceso,version) AS VARCHAR) AS hasta_exclusivo,\\n centavos FROM cambios ORDER BY id_pedido,fecha_proceso;\",\"expected\":[[\"P001\",\"2026-12-21\",\"2026-12-23\",10050],[\"P001\",\"2026-12-23\",null,11500],[\"P002\",\"2026-12-21\",\"2026-12-23\",2525],[\"P002\",\"2026-12-23\",null,3000],[\"P004\",\"2026-12-21\",\"2026-12-24\",7425],[\"P004\",\"2026-12-24\",null,8000]]}]},{\"n\":\"05\",\"title\":\"Acumulados y medias móviles\",\"intro\":\"ROWS cuenta observaciones; RANGE con intervalo cuenta tiempo. Un día sin dato no es un día con importe cero.\",\"cases\":[{\"name\":\"Acumulado y media de dos observaciones\",\"sql\":\"SELECT CAST(dia AS VARCHAR), SUM(centavos) OVER (ORDER BY dia ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS acumulado,\\n CAST(AVG(centavos) OVER (ORDER BY dia ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS DECIMAL(10,2)) AS media\\nFROM mediciones ORDER BY dia;\",\"expected\":[[\"2026-12-21\",100,\"100.00\"],[\"2026-12-22\",300,\"150.00\"],[\"2026-12-24\",600,\"250.00\"]]},{\"name\":\"Media del día y del día anterior\",\"sql\":\"SELECT CAST(dia AS VARCHAR), CAST(AVG(centavos) OVER (ORDER BY dia RANGE BETWEEN INTERVAL '1 day' PRECEDING AND CURRENT ROW) AS DECIMAL(10,2)) AS media\\nFROM mediciones ORDER BY dia;\",\"expected\":[[\"2026-12-21\",\"100.00\"],[\"2026-12-22\",\"150.00\"],[\"2026-12-24\",\"300.00\"]]}]},{\"n\":\"06\",\"title\":\"EXPLAIN y EXPLAIN ANALYZE\",\"intro\":\"El primero estima un plan, el segundo ejecuta y mide. Comparar resultados, filtros y cardinalidades; no asegurar tiempos universales.\",\"cases\":[{\"name\":\"Consulta filtrada y agregada\",\"sql\":\"SELECT COUNT(*) AS filas, SUM(centavos) AS total FROM escala WHERE grupo=3;\",\"expected\":[[10000,49998000000]]},{\"name\":\"Mismo filtro expresado con módulo\",\"sql\":\"SELECT COUNT(*) AS filas, SUM(centavos) AS total FROM escala WHERE id % 10=3;\",\"expected\":[[10000,49998000000]]}]},{\"n\":\"07\",\"title\":\"Índices\",\"intro\":\"DuckDB utiliza zonemaps y ART; PostgreSQL usa B-tree habitualmente. Los índices tienen costes de mantenimiento y no aceleran todas las agregaciones.\",\"cases\":[{\"name\":\"Búsqueda puntual antes de indexar\",\"sql\":\"SELECT id, centavos FROM escala WHERE id=78901;\",\"expected\":[[78901,7890100]]},{\"name\":\"Búsqueda puntual después de indexar\",\"sql\":\"CREATE INDEX IF NOT EXISTS idx_escala_id ON escala(id);\\nSELECT id, centavos FROM escala WHERE id=78901;\",\"expected\":[[78901,7890100]]}]},{\"n\":\"08\",\"title\":\"Proyecto de cohortes y retención\",\"intro\":\"Primera actividad mensual define la cohorte, un cliente cuenta una vez por mes. Cierre antes de abril 2026: 0 es ausencia observable; NULL es período futuro no observable. La reactivación es posible.\",\"cases\":[{\"name\":\"Matriz larga de retención\",\"sql\":\"WITH clientes_mes AS (\\n SELECT id_cliente, CAST(date_trunc('month', fecha) AS DATE) AS mes\\n FROM actividad\\n WHERE fecha < DATE '2026-04-01'\\n GROUP BY id_cliente, CAST(date_trunc('month', fecha) AS DATE)\\n), primera AS (\\n SELECT id_cliente, mes, MIN(mes) OVER (PARTITION BY id_cliente) AS cohorte\\n FROM clientes_mes\\n), base AS (\\n SELECT cohorte, COUNT(*) AS inicial\\n FROM primera WHERE mes = cohorte GROUP BY cohorte\\n), activos AS (\\n SELECT cohorte, date_diff('month', cohorte, mes) AS periodo, COUNT(*) AS activos\\n FROM primera GROUP BY cohorte, periodo\\n), grilla AS (\\n SELECT b.cohorte, p.periodo, b.inicial,\\n   b.cohorte + p.periodo * INTERVAL '1 month' < DATE '2026-04-01' AS observable\\n FROM base b CROSS JOIN range(4) p(periodo)\\n)\\nSELECT CAST(g.cohorte AS VARCHAR) AS cohorte, g.periodo, g.inicial,\\n CASE WHEN g.observable THEN COALESCE(a.activos,0) END AS activos,\\n CASE WHEN g.observable THEN CAST(ROUND(100.0 * COALESCE(a.activos,0) / g.inicial,2) AS DECIMAL(5,2)) END AS retencion\\nFROM grilla g LEFT JOIN activos a ON g.cohorte = a.cohorte AND g.periodo = a.periodo\\nORDER BY g.cohorte, g.periodo;\",\"expected\":[[\"2025-12-01\",0,1,1,\"100.00\"],[\"2025-12-01\",1,1,0,\"0.00\"],[\"2025-12-01\",2,1,0,\"0.00\"],[\"2025-12-01\",3,1,0,\"0.00\"],[\"2026-01-01\",0,3,3,\"100.00\"],[\"2026-01-01\",1,3,1,\"33.33\"],[\"2026-01-01\",2,3,2,\"66.67\"],[\"2026-01-01\",3,3,null,null],[\"2026-02-01\",0,2,2,\"100.00\"],[\"2026-02-01\",1,2,1,\"50.00\"],[\"2026-02-01\",2,2,null,null],[\"2026-02-01\",3,2,null,null],[\"2026-03-01\",0,1,1,\"100.00\"],[\"2026-03-01\",1,1,null,null],[\"2026-03-01\",2,1,null,null],[\"2026-03-01\",3,1,null,null]]},{\"name\":\"Matriz de cohortes para visualizar\",\"sql\":\"WITH retencion AS (WITH clientes_mes AS (\\n SELECT id_cliente, CAST(date_trunc('month', fecha) AS DATE) AS mes\\n FROM actividad\\n WHERE fecha < DATE '2026-04-01'\\n GROUP BY id_cliente, CAST(date_trunc('month', fecha) AS DATE)\\n), primera AS (\\n SELECT id_cliente, mes, MIN(mes) OVER (PARTITION BY id_cliente) AS cohorte\\n FROM clientes_mes\\n), base AS (\\n SELECT cohorte, COUNT(*) AS inicial\\n FROM primera WHERE mes = cohorte GROUP BY cohorte\\n), activos AS (\\n SELECT cohorte, date_diff('month', cohorte, mes) AS periodo, COUNT(*) AS activos\\n FROM primera GROUP BY cohorte, periodo\\n), grilla AS (\\n SELECT b.cohorte, p.periodo, b.inicial,\\n   b.cohorte + p.periodo * INTERVAL '1 month' < DATE '2026-04-01' AS observable\\n FROM base b CROSS JOIN range(4) p(periodo)\\n)\\nSELECT CAST(g.cohorte AS VARCHAR) AS cohorte, g.periodo, g.inicial,\\n CASE WHEN g.observable THEN COALESCE(a.activos,0) END AS activos,\\n CASE WHEN g.observable THEN CAST(ROUND(100.0 * COALESCE(a.activos,0) / g.inicial,2) AS DECIMAL(5,2)) END AS retencion\\nFROM grilla g LEFT JOIN activos a ON g.cohorte = a.cohorte AND g.periodo = a.periodo\\nORDER BY g.cohorte, g.periodo)\\nSELECT cohorte, MAX(inicial) AS clientes,\\n MAX(CASE WHEN periodo=0 THEN retencion END) AS m0,\\n MAX(CASE WHEN periodo=1 THEN retencion END) AS m1,\\n MAX(CASE WHEN periodo=2 THEN retencion END) AS m2,\\n MAX(CASE WHEN periodo=3 THEN retencion END) AS m3\\nFROM retencion GROUP BY cohorte ORDER BY cohorte;\",\"expected\":[[\"2025-12-01\",1,\"100.00\",\"0.00\",\"0.00\",\"0.00\"],[\"2026-01-01\",3,\"100.00\",\"33.33\",\"66.67\",null],[\"2026-02-01\",2,\"100.00\",\"50.00\",null,null],[\"2026-03-01\",1,\"100.00\",null,null,null]]}]}]")

def normalizar(filas):
    return [[str(valor) if isinstance(valor, Decimal) else valor for valor in fila] for fila in filas]

def comprobar(con, nombre, consulta, esperado):
    print(f"\n{nombre}\n{consulta}")
    obtenido = normalizar(con.execute(consulta).fetchall())
    assert obtenido == esperado, f"{nombre}: {obtenido!r} != {esperado!r}"
    print("OK:", obtenido)
    return obtenido

def formatos(con):
    with TemporaryDirectory() as carpeta:
        p = str(Path(carpeta) / "historial.parquet")
        j = str(Path(carpeta) / "historial.json")
        consulta = "SELECT id_pedido, fecha_proceso, centavos, version FROM historial"
        con.execute(f"COPY ({consulta}) TO ? (FORMAT PARQUET)", [p])
        con.execute(f"COPY ({consulta}) TO ? (FORMAT JSON, ARRAY true)", [j])
        con.execute("CREATE OR REPLACE TABLE hist_parquet AS SELECT id_pedido,fecha_proceso,centavos,version FROM read_parquet(?)", [p])
        con.execute("CREATE OR REPLACE TABLE hist_json AS SELECT id_pedido, CAST(fecha_proceso AS DATE) AS fecha_proceso, centavos,version FROM read_json_auto(?)", [j])
        for tabla in ("hist_parquet", "hist_json"):
            columnas = "id_pedido, fecha_proceso, centavos, version"
            diferencia = con.execute(f"""SELECT COUNT(*) FROM (
                (SELECT {columnas} FROM historial EXCEPT ALL SELECT {columnas} FROM {tabla})
                UNION ALL
                (SELECT {columnas} FROM {tabla} EXCEPT ALL SELECT {columnas} FROM historial)
            ) d""").fetchone()[0]
            assert diferencia == 0, (tabla, diferencia)
        print("Parquet y JSON: igualdad multiconjunto verificada, incluidos duplicados.")

def plan(con, consulta, analizar=False):
    prefijo = "EXPLAIN ANALYZE " if analizar else "EXPLAIN "
    resultado = con.execute(prefijo + consulta).fetchall()
    assert resultado and any(str(fila[1]).strip() for fila in resultado)
    print(prefijo + consulta)
    for fila in resultado:
        print(fila[1])
    return resultado

def matriz_visual(filas):
    # Texto en terminal; HTML con colores en Colab, sin librerías adicionales.
    titulos = ["Cohorte", "Clientes", "M0", "M1", "M2", "M3"]
    print(" | ".join(titulos))
    for fila in filas:
        print(" | ".join("—" if v is None else str(v) for v in fila))
    html = ["<table><thead><tr>" + "".join(f"<th>{t}</th>" for t in titulos) + "</tr></thead><tbody>"]
    for fila in filas:
        html.append("<tr>" + "".join(
            f"<td style='padding:8px;text-align:center;background:{'#e5e7eb' if v is None else ('#d9f99d' if i>=2 and float(v)>=75 else '#99f6e4' if i>=2 and float(v)>0 else '#fef3c7' if i>=2 else '#fff')};color:#102536'>"
            + ("—" if v is None else f"{v}%" if i>=2 else str(v)) + "</td>"
            for i, v in enumerate(fila)) + "</tr>")
    return "".join(html) + "</tbody></table>"


def consulta_http():
    # Ejercicio opcional: requiere conexión a internet y descarga de httpfs.
    with TemporaryDirectory() as temporal, duckdb.connect(":memory:") as remoto:
        remoto.execute("SET extension_directory = ?", [temporal])
        remoto.execute("INSTALL httpfs")
        remoto.execute("LOAD httpfs")
        filas = remoto.execute("SELECT COUNT(*) FROM read_parquet('https://duckdb.org/data/prices.parquet')").fetchone()[0]
        print("Parquet público por HTTPS:", filas, "filas")
        return filas

def ejecutar():
    con = duckdb.connect(":memory:")
    try:
        con.execute(ESQUEMA)
        total = 0
        for leccion in LECCIONES:
            print(f"\n=== {leccion['n']} · {leccion['title']} ===")
            if leccion["n"] == "01":
                formatos(con)
            elif leccion["n"] == "06":
                plan(con, "SELECT COUNT(*), SUM(centavos) FROM escala WHERE grupo=3")
                plan(con, "SELECT COUNT(*), SUM(centavos) FROM escala WHERE grupo=3", analizar=True)
                plan(con, "SELECT COUNT(*), SUM(centavos) FROM escala WHERE id % 10=3", analizar=True)
            elif leccion["n"] == "07":
                con.execute("DROP INDEX IF EXISTS idx_escala_id")
                plan(con, "SELECT id,centavos FROM escala WHERE id=78901", analizar=True)
            for caso in leccion["cases"]:
                resultado = comprobar(con, caso["name"], caso["sql"], caso["expected"])
                total += 1
            if leccion["n"] == "07":
                plan(con, "SELECT id,centavos FROM escala WHERE id=78901", analizar=True)
            if leccion["n"] == "08":
                matriz_visual(resultado)
        print(f"\n{total} consultas comprobadas.")
    finally:
        con.close()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--http", action="store_true", help="Ejecutar lectura HTTPS adicional")
    args = parser.parse_args()
    ejecutar()
    if args.http:
        consulta_http()
