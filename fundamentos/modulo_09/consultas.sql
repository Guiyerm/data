-- Ejecutar solo en una base DuckDB descartable.
-- Parquet y JSON: ejecutar las comprobaciones de archivo desde Python/Colab.
CREATE OR REPLACE TABLE historial (
 id_pedido VARCHAR, fecha_proceso DATE, centavos BIGINT, version INTEGER,
 PRIMARY KEY (id_pedido, version)
);
INSERT INTO historial VALUES
 ('P001','2026-12-21',10050,1),('P001','2026-12-22',10050,2),
 ('P001','2026-12-23',11500,3),('P001','2026-12-24',11500,4),
 ('P002','2026-12-21',2525,1),('P002','2026-12-23',3000,2),
 ('P004','2026-12-21',7425,1),('P004','2026-12-22',7425,2),('P004','2026-12-24',8000,3),
 ('P009','2026-12-24',1000,1),('P009','2026-12-24',1200,2);
CREATE OR REPLACE TABLE ventas (
 id_venta VARCHAR, segmento VARCHAR, centavos BIGINT
);
INSERT INTO ventas VALUES ('V01','A',100),('V02','A',100),('V03','A',80),('V04','B',200),('V05','B',150);
CREATE OR REPLACE TABLE mediciones (dia DATE, centavos BIGINT);
INSERT INTO mediciones VALUES ('2026-12-21',100),('2026-12-22',200),('2026-12-24',300);
CREATE OR REPLACE TABLE actividad (id_evento VARCHAR PRIMARY KEY, id_cliente VARCHAR, fecha DATE);
INSERT INTO actividad VALUES
 ('E00','C00','2025-12-05'),
 ('E01','C01','2026-01-02'),('E02','C01','2026-01-20'),('E03','C01','2026-02-03'),('E04','C01','2026-03-01'),
 ('E05','C02','2026-01-15'),('E06','C03','2026-01-18'),('E07','C03','2026-03-07'),
 ('E08','C04','2026-02-05'),('E09','C04','2026-03-10'),('E10','C05','2026-02-10'),('E11','C06','2026-03-31'),
 ('E12','C07','2026-04-01');
CREATE OR REPLACE TABLE escala AS SELECT i AS id, i % 10 AS grupo, i * 100 AS centavos FROM range(100000) t(i);

-- 01 · DuckDB avanzado
-- Generar calendario de cuatro días
SELECT CAST(CAST(dia AS DATE) AS VARCHAR)
FROM generate_series(DATE '2026-12-21', DATE '2026-12-24', INTERVAL '1 day') t(dia)
ORDER BY dia;
-- Resultado: [["2026-12-21"],["2026-12-22"],["2026-12-23"],["2026-12-24"]]

-- 02 · El problema de las funciones ventana
-- Total de segmento sin perder detalle
SELECT id_venta, segmento, centavos, SUM(centavos) OVER (PARTITION BY segmento) AS total_segmento
FROM ventas ORDER BY id_venta;
-- Resultado: [["V01","A",100,280],["V02","A",100,280],["V03","A",80,280],["V04","B",200,350],["V05","B",150,350]]

-- Contraste con agregación
SELECT segmento, COUNT(*) AS filas, SUM(centavos) AS total FROM ventas GROUP BY segmento ORDER BY segmento;
-- Resultado: [["A",3,280],["B",2,350]]

-- 03 · ROW_NUMBER, RANK y DENSE_RANK
-- Empates y desempates
SELECT id_venta, ROW_NUMBER() OVER (PARTITION BY segmento ORDER BY centavos DESC,id_venta) AS rn,
 RANK() OVER (PARTITION BY segmento ORDER BY centavos DESC) AS ranking,
 DENSE_RANK() OVER (PARTITION BY segmento ORDER BY centavos DESC) AS denso
FROM ventas ORDER BY id_venta;
-- Resultado: [["V01",1,1,1],["V02",2,1,1],["V03",3,3,2],["V04",1,1,1],["V05",2,2,2]]

-- Dos posiciones por segmento con empates
WITH puestos AS (
 SELECT id_venta, segmento, DENSE_RANK() OVER (PARTITION BY segmento ORDER BY centavos DESC) AS puesto
 FROM ventas
)
SELECT id_venta, puesto FROM puestos WHERE puesto <= 2 ORDER BY id_venta;
-- Resultado: [["V01",1],["V02",1],["V03",2],["V04",1],["V05",2]]

-- Marcar versiones contradictorias antes de elegir vigente
SELECT id_pedido, CAST(fecha_proceso AS VARCHAR) FROM (SELECT id_pedido, fecha_proceso FROM historial
GROUP BY id_pedido, fecha_proceso HAVING MIN(centavos) <> MAX(centavos)) c ORDER BY id_pedido;
-- Resultado: [["P009","2026-12-24"]]

-- Stock vigente sin arbitrar conflictos
WITH conflictos AS (SELECT id_pedido, fecha_proceso FROM historial
GROUP BY id_pedido, fecha_proceso HAVING MIN(centavos) <> MAX(centavos)),
 ordenado AS (
 SELECT h.id_pedido, h.centavos, h.fecha_proceso,
 ROW_NUMBER() OVER (PARTITION BY h.id_pedido ORDER BY h.fecha_proceso DESC,h.version DESC) AS rn
 FROM historial h
 WHERE NOT EXISTS (SELECT 1 FROM conflictos c WHERE c.id_pedido=h.id_pedido)
 )
SELECT id_pedido,centavos,CAST(fecha_proceso AS VARCHAR) FROM ordenado WHERE rn=1 ORDER BY id_pedido;
-- Resultado: [["P001",11500,"2026-12-24"],["P002",3000,"2026-12-23"],["P004",8000,"2026-12-24"]]

-- 04 · LAG y LEAD
-- Detección de cambios (sin reaparición ficticia)
SELECT id_pedido, CAST(fecha_proceso AS VARCHAR), centavos FROM (WITH comparativa AS (
 SELECT id_pedido, fecha_proceso, version, centavos,
 LAG(centavos) OVER (PARTITION BY id_pedido ORDER BY fecha_proceso,version) AS anterior
 FROM historial h
 WHERE NOT EXISTS (SELECT 1 FROM historial x WHERE x.id_pedido=h.id_pedido
 GROUP BY x.id_pedido,x.fecha_proceso HAVING MIN(x.centavos) <> MAX(x.centavos))
)
SELECT id_pedido, fecha_proceso, version, centavos FROM comparativa
WHERE anterior IS DISTINCT FROM centavos) c ORDER BY id_pedido,fecha_proceso;
-- Resultado: [["P001","2026-12-21",10050],["P001","2026-12-23",11500],["P002","2026-12-21",2525],["P002","2026-12-23",3000],["P004","2026-12-21",7425],["P004","2026-12-24",8000]]

-- Intervalos de vigencia sobre cambios reales
WITH cambios AS (WITH comparativa AS (
 SELECT id_pedido, fecha_proceso, version, centavos,
 LAG(centavos) OVER (PARTITION BY id_pedido ORDER BY fecha_proceso,version) AS anterior
 FROM historial h
 WHERE NOT EXISTS (SELECT 1 FROM historial x WHERE x.id_pedido=h.id_pedido
 GROUP BY x.id_pedido,x.fecha_proceso HAVING MIN(x.centavos) <> MAX(x.centavos))
)
SELECT id_pedido, fecha_proceso, version, centavos FROM comparativa
WHERE anterior IS DISTINCT FROM centavos)
SELECT id_pedido, CAST(fecha_proceso AS VARCHAR) AS desde,
 CAST(LEAD(fecha_proceso) OVER (PARTITION BY id_pedido ORDER BY fecha_proceso,version) AS VARCHAR) AS hasta_exclusivo,
 centavos FROM cambios ORDER BY id_pedido,fecha_proceso;
-- Resultado: [["P001","2026-12-21","2026-12-23",10050],["P001","2026-12-23",null,11500],["P002","2026-12-21","2026-12-23",2525],["P002","2026-12-23",null,3000],["P004","2026-12-21","2026-12-24",7425],["P004","2026-12-24",null,8000]]

-- 05 · Acumulados y medias móviles
-- Acumulado y media de dos observaciones
SELECT CAST(dia AS VARCHAR), SUM(centavos) OVER (ORDER BY dia ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS acumulado,
 CAST(AVG(centavos) OVER (ORDER BY dia ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS DECIMAL(10,2)) AS media
FROM mediciones ORDER BY dia;
-- Resultado: [["2026-12-21",100,"100.00"],["2026-12-22",300,"150.00"],["2026-12-24",600,"250.00"]]

-- Media del día y del día anterior
SELECT CAST(dia AS VARCHAR), CAST(AVG(centavos) OVER (ORDER BY dia RANGE BETWEEN INTERVAL '1 day' PRECEDING AND CURRENT ROW) AS DECIMAL(10,2)) AS media
FROM mediciones ORDER BY dia;
-- Resultado: [["2026-12-21","100.00"],["2026-12-22","150.00"],["2026-12-24","300.00"]]

-- 06 · EXPLAIN y EXPLAIN ANALYZE
-- Consulta filtrada y agregada
SELECT COUNT(*) AS filas, SUM(centavos) AS total FROM escala WHERE grupo=3;
-- Resultado: [[10000,49998000000]]

-- Mismo filtro expresado con módulo
SELECT COUNT(*) AS filas, SUM(centavos) AS total FROM escala WHERE id % 10=3;
-- Resultado: [[10000,49998000000]]

-- 07 · Índices
-- Búsqueda puntual antes de indexar
SELECT id, centavos FROM escala WHERE id=78901;
-- Resultado: [[78901,7890100]]

-- Búsqueda puntual después de indexar
CREATE INDEX IF NOT EXISTS idx_escala_id ON escala(id);
SELECT id, centavos FROM escala WHERE id=78901;
-- Resultado: [[78901,7890100]]

-- 08 · Proyecto de cohortes y retención
-- Matriz larga de retención
WITH clientes_mes AS (
 SELECT id_cliente, CAST(date_trunc('month', fecha) AS DATE) AS mes
 FROM actividad
 WHERE fecha < DATE '2026-04-01'
 GROUP BY id_cliente, CAST(date_trunc('month', fecha) AS DATE)
), primera AS (
 SELECT id_cliente, mes, MIN(mes) OVER (PARTITION BY id_cliente) AS cohorte
 FROM clientes_mes
), base AS (
 SELECT cohorte, COUNT(*) AS inicial
 FROM primera WHERE mes = cohorte GROUP BY cohorte
), activos AS (
 SELECT cohorte, date_diff('month', cohorte, mes) AS periodo, COUNT(*) AS activos
 FROM primera GROUP BY cohorte, periodo
), grilla AS (
 SELECT b.cohorte, p.periodo, b.inicial,
   b.cohorte + p.periodo * INTERVAL '1 month' < DATE '2026-04-01' AS observable
 FROM base b CROSS JOIN range(4) p(periodo)
)
SELECT CAST(g.cohorte AS VARCHAR) AS cohorte, g.periodo, g.inicial,
 CASE WHEN g.observable THEN COALESCE(a.activos,0) END AS activos,
 CASE WHEN g.observable THEN CAST(ROUND(100.0 * COALESCE(a.activos,0) / g.inicial,2) AS DECIMAL(5,2)) END AS retencion
FROM grilla g LEFT JOIN activos a ON g.cohorte = a.cohorte AND g.periodo = a.periodo
ORDER BY g.cohorte, g.periodo;
-- Resultado: [["2025-12-01",0,1,1,"100.00"],["2025-12-01",1,1,0,"0.00"],["2025-12-01",2,1,0,"0.00"],["2025-12-01",3,1,0,"0.00"],["2026-01-01",0,3,3,"100.00"],["2026-01-01",1,3,1,"33.33"],["2026-01-01",2,3,2,"66.67"],["2026-01-01",3,3,null,null],["2026-02-01",0,2,2,"100.00"],["2026-02-01",1,2,1,"50.00"],["2026-02-01",2,2,null,null],["2026-02-01",3,2,null,null],["2026-03-01",0,1,1,"100.00"],["2026-03-01",1,1,null,null],["2026-03-01",2,1,null,null],["2026-03-01",3,1,null,null]]

-- Matriz de cohortes para visualizar
WITH retencion AS (WITH clientes_mes AS (
 SELECT id_cliente, CAST(date_trunc('month', fecha) AS DATE) AS mes
 FROM actividad
 WHERE fecha < DATE '2026-04-01'
 GROUP BY id_cliente, CAST(date_trunc('month', fecha) AS DATE)
), primera AS (
 SELECT id_cliente, mes, MIN(mes) OVER (PARTITION BY id_cliente) AS cohorte
 FROM clientes_mes
), base AS (
 SELECT cohorte, COUNT(*) AS inicial
 FROM primera WHERE mes = cohorte GROUP BY cohorte
), activos AS (
 SELECT cohorte, date_diff('month', cohorte, mes) AS periodo, COUNT(*) AS activos
 FROM primera GROUP BY cohorte, periodo
), grilla AS (
 SELECT b.cohorte, p.periodo, b.inicial,
   b.cohorte + p.periodo * INTERVAL '1 month' < DATE '2026-04-01' AS observable
 FROM base b CROSS JOIN range(4) p(periodo)
)
SELECT CAST(g.cohorte AS VARCHAR) AS cohorte, g.periodo, g.inicial,
 CASE WHEN g.observable THEN COALESCE(a.activos,0) END AS activos,
 CASE WHEN g.observable THEN CAST(ROUND(100.0 * COALESCE(a.activos,0) / g.inicial,2) AS DECIMAL(5,2)) END AS retencion
FROM grilla g LEFT JOIN activos a ON g.cohorte = a.cohorte AND g.periodo = a.periodo
ORDER BY g.cohorte, g.periodo)
SELECT cohorte, MAX(inicial) AS clientes,
 MAX(CASE WHEN periodo=0 THEN retencion END) AS m0,
 MAX(CASE WHEN periodo=1 THEN retencion END) AS m1,
 MAX(CASE WHEN periodo=2 THEN retencion END) AS m2,
 MAX(CASE WHEN periodo=3 THEN retencion END) AS m3
FROM retencion GROUP BY cohorte ORDER BY cohorte;
-- Resultado: [["2025-12-01",1,"100.00","0.00","0.00","0.00"],["2026-01-01",3,"100.00","33.33","66.67",null],["2026-02-01",2,"100.00","50.00",null,null],["2026-03-01",1,"100.00",null,null,null]]
