-- SQL de práctica. Ejecutar en una base DuckDB vacía / descartable.
-- Las operaciones CREATE OR REPLACE afectan tablas de esta base.
-- El ejercicio 12 utiliza archivos temporales en el script y el notebook.
CREATE OR REPLACE TABLE origen (
 id_pedido VARCHAR PRIMARY KEY, fecha DATE NOT NULL,
 centavos BIGINT NOT NULL CHECK (centavos > 0), id_cliente VARCHAR
);
INSERT INTO origen VALUES
 ('P001', DATE '2026-12-21', 10050, 'C01'),
 ('P002', DATE '2026-12-21', 2525, 'C02'),
 ('P004', DATE '2026-12-21', 7425, NULL);
CREATE OR REPLACE TABLE destino AS SELECT id_pedido, fecha, centavos, id_cliente FROM origen WHERE id_pedido <> 'P002';
INSERT INTO destino VALUES ('P009', DATE '2026-12-21', 2525, 'C02');
CREATE OR REPLACE TABLE clientes (id_cliente VARCHAR PRIMARY KEY, segmento VARCHAR);
INSERT INTO clientes VALUES ('C01', 'Premium'), ('C02', 'General'), ('C03', 'General');
CREATE OR REPLACE TABLE segmentos (segmento VARCHAR PRIMARY KEY, prioridad INTEGER);
INSERT INTO segmentos VALUES ('Premium', 1), ('General', 2);
CREATE OR REPLACE TABLE destino_control AS SELECT id_pedido, fecha, centavos, id_cliente FROM destino;
INSERT INTO destino_control VALUES ('P001', DATE '2026-12-21', 10050, 'C01');
CREATE OR REPLACE TABLE eventos (id_evento VARCHAR, instante TIMESTAMP);
INSERT INTO eventos VALUES ('E00', TIMESTAMP '2026-11-30 23:59:59'), ('E01', TIMESTAMP '2026-12-01 00:00:00'), ('E02', TIMESTAMP '2026-12-31 23:59:59.999999'), ('E03', TIMESTAMP '2027-01-01 00:00:00');
CREATE OR REPLACE TABLE importes (id_pedido VARCHAR, centavos BIGINT);
INSERT INTO importes VALUES ('A', 0), ('B', NULL), ('C', 25);

-- 01: Laboratorio DuckDB
-- Comprobar el lote de origen
SELECT id_pedido, centavos FROM origen ORDER BY id_pedido;
-- Esperado: [["P001",10050],["P002",2525],["P004",7425]]

-- Calcular importes exactos
SELECT 10050 + 2525 + 7425 AS total_centavos;
-- Esperado: [[20000]]

-- 02: SELECT, FROM y WHERE
-- Pedidos del día con importe mínimo de $50
SELECT id_pedido, centavos
FROM origen
WHERE fecha = DATE '2026-12-21' AND centavos >= 5000
ORDER BY id_pedido;
-- Esperado: [["P001",10050],["P004",7425]]

-- Combinar condiciones con paréntesis
SELECT id_pedido
FROM origen
WHERE fecha = DATE '2026-12-21'
  AND (id_cliente = 'C02' OR id_cliente IS NULL)
ORDER BY id_pedido;
-- Esperado: [["P002"],["P004"]]

-- 03: Orden, límite y filtros
-- Dos pedidos mayores, con desempate
SELECT id_pedido, centavos FROM origen
ORDER BY centavos DESC, id_pedido LIMIT 2;
-- Esperado: [["P001",10050],["P004",7425]]

-- Rango inclusivo, IN y LIKE
SELECT id_pedido FROM origen
WHERE centavos BETWEEN 2525 AND 7425
  AND id_pedido IN ('P002','P004') AND id_pedido LIKE 'P%'
ORDER BY id_pedido;
-- Esperado: [["P002"],["P004"]]

-- Categorías únicas de catálogo
SELECT DISTINCT segmento FROM clientes ORDER BY segmento;
-- Esperado: [["General"],["Premium"]]

-- 04: Agregaciones
-- Conteo, suma, promedio, mínimo y máximo
SELECT COUNT(*) AS filas, SUM(centavos) AS total,
       CAST(ROUND(AVG(centavos), 2) AS DECIMAL(18,2)) AS media,
       MIN(centavos) AS minimo, MAX(centavos) AS maximo
FROM origen;
-- Esperado: [[3,20000,"6666.67",2525,10050]]

-- Totales iguales en ambas etapas
SELECT 'origen' AS etapa, COUNT(*) AS filas, SUM(centavos) AS total FROM origen
UNION ALL
SELECT 'destino', COUNT(*), SUM(centavos) FROM destino
ORDER BY etapa;
-- Esperado: [["destino",3,20000],["origen",3,20000]]

-- 05: GROUP BY y HAVING
-- Resumen diario
SELECT CAST(fecha AS VARCHAR) AS dia, COUNT(*) AS pedidos, SUM(centavos) AS total
FROM origen GROUP BY fecha ORDER BY fecha;
-- Esperado: [["2026-12-21",3,20000]]

-- Duplicado del lote de control
SELECT id_pedido, COUNT(*) AS copias
FROM destino_control GROUP BY id_pedido HAVING COUNT(*) > 1
ORDER BY id_pedido;
-- Esperado: [["P001",2]]

-- 06: INNER y LEFT JOIN
-- Clientes conocidos
SELECT o.id_pedido, c.segmento
FROM origen o INNER JOIN clientes c ON o.id_cliente = c.id_cliente
ORDER BY o.id_pedido;
-- Esperado: [["P001","Premium"],["P002","General"]]

-- Pedidos con y sin cliente
SELECT o.id_pedido, c.segmento
FROM origen o LEFT JOIN clientes c ON o.id_cliente = c.id_cliente
ORDER BY o.id_pedido;
-- Esperado: [["P001","Premium"],["P002","General"],["P004",null]]

-- 07: JOINs múltiples y anti-joins
-- Cruce de tres tablas
SELECT o.id_pedido, c.segmento, s.prioridad
FROM origen o JOIN clientes c ON o.id_cliente = c.id_cliente
JOIN segmentos s ON c.segmento = s.segmento
ORDER BY o.id_pedido;
-- Esperado: [["P001","Premium",1],["P002","General",2]]

-- Conciliación de claves
SELECT 'FALTANTE' AS diferencia, o.id_pedido
FROM origen o ANTI JOIN destino d ON o.id_pedido = d.id_pedido
UNION ALL
SELECT 'SOBRANTE', d.id_pedido
FROM destino d ANTI JOIN origen o ON d.id_pedido = o.id_pedido
ORDER BY diferencia, id_pedido;
-- Esperado: [["FALTANTE","P002"],["SOBRANTE","P009"]]

-- Self-join: pares del mismo segmento
SELECT a.id_cliente, b.id_cliente
FROM clientes a JOIN clientes b ON a.segmento = b.segmento AND a.id_cliente < b.id_cliente
ORDER BY a.id_cliente, b.id_cliente;
-- Esperado: [["C02","C03"]]

-- CROSS JOIN de segmentos y días
SELECT c.segmento, CAST(f.dia AS VARCHAR)
FROM segmentos c CROSS JOIN (VALUES (DATE '2026-12-21'), (DATE '2026-12-22')) f(dia)
ORDER BY c.segmento, f.dia;
-- Esperado: [["General","2026-12-21"],["General","2026-12-22"],["Premium","2026-12-21"],["Premium","2026-12-22"]]

-- 08: Subconsultas y CTEs
-- Pedidos por encima de la media
SELECT id_pedido FROM origen
WHERE centavos > (SELECT AVG(centavos) FROM origen)
ORDER BY id_pedido;
-- Esperado: [["P001"],["P004"]]

-- Conciliación por clave y contenido
WITH diferencias AS (
  SELECT COALESCE(o.id_pedido, d.id_pedido) AS id_pedido,
    CASE WHEN o.id_pedido IS NULL THEN 'SOBRANTE'
         WHEN d.id_pedido IS NULL THEN 'FALTANTE'
         WHEN o.centavos IS DISTINCT FROM d.centavos
           OR o.fecha IS DISTINCT FROM d.fecha
           OR o.id_cliente IS DISTINCT FROM d.id_cliente THEN 'CAMBIO'
         ELSE 'OK' END AS estado
  FROM origen o FULL OUTER JOIN destino d ON o.id_pedido = d.id_pedido
)
SELECT estado, COUNT(*) AS cantidad
FROM diferencias GROUP BY estado ORDER BY estado;
-- Esperado: [["FALTANTE",1],["OK",2],["SOBRANTE",1]]

-- 09: CREATE, INSERT, UPDATE y DELETE
-- Escrituras con filtros
CREATE OR REPLACE TABLE ensayo (id_pedido VARCHAR PRIMARY KEY, centavos BIGINT);
INSERT INTO ensayo VALUES ('T001', 100), ('T002', 200);
UPDATE ensayo SET centavos = 150 WHERE id_pedido = 'T001';
DELETE FROM ensayo WHERE id_pedido = 'T002';
SELECT id_pedido, centavos FROM ensayo ORDER BY id_pedido;
-- Esperado: [["T001",150]]

-- Datos originales intactos
SELECT (SELECT COUNT(*) FROM origen), (SELECT COUNT(*) FROM destino);
-- Esperado: [[3,3]]

-- 10: NULLs
-- Medir importes presentes y faltantes
SELECT COUNT(*) AS filas, COUNT(centavos) AS registrados,
  COUNT(*) - COUNT(centavos) AS faltantes, SUM(centavos) AS total
FROM importes;
-- Esperado: [[3,2,1,25]]

-- Distinguir nulo y cero
SELECT id_pedido, CASE WHEN centavos IS NULL THEN 'FALTANTE'
  WHEN centavos = 0 THEN 'CERO' ELSE 'PRESENTE' END AS estado
FROM importes ORDER BY id_pedido;
-- Esperado: [["A","CERO"],["B","FALTANTE"],["C","PRESENTE"]]

-- 11: Fechas sin bugs
-- Cierre mensual correcto
SELECT id_evento FROM eventos
WHERE instante >= TIMESTAMP '2026-12-01 00:00:00'
  AND instante < TIMESTAMP '2027-01-01 00:00:00'
ORDER BY id_evento;
-- Esperado: [["E01"],["E02"]]

-- Demostrar el error de cerrar a medianoche del último día
SELECT id_evento FROM eventos
WHERE instante BETWEEN TIMESTAMP '2026-12-01 00:00:00'
  AND TIMESTAMP '2026-12-31 00:00:00'
ORDER BY id_evento;
-- Esperado: [["E01"]]
