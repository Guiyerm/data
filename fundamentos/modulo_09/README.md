# 09 · SQL analítico avanzado

Ocho lecciones y 18 comprobaciones propias en el orden de [BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/sql-avanzado). No se reproducen los cuestionarios del sitio ni se registra allí la finalización. El laboratorio reutiliza IDs e importes ficticios de las prácticas anteriores y agrega versiones de pedidos, ventas y actividad de clientes simulada.

## Ejecutar

Desde la raíz de la rama de estudios, en PowerShell:

```powershell
cd fundamentos/modulo_09
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe practica_sql_avanzado.py
# opcional: lectura de un Parquet público por HTTPS
.venv\Scripts\python.exe practica_sql_avanzado.py --http
```

En Linux/macOS usar `.venv/bin/python`. La base se crea en memoria y los archivos se escriben en un directorio temporal.

- [Python](practica_sql_avanzado.py), [notebook compatible con Colab](practica_sql_avanzado.ipynb), [SQL](consultas.sql), [matriz esperada CSV](retencion_esperada.csv).
- Ejecutar `consultas.sql` solo en una base de práctica descartable. La parte de Parquet, JSON, planes detallados e HTTP se ejecuta desde Python o Colab.
- No hay datos, credenciales ni código de ningún banco o empleador.

## Temario y prácticas

| Lección | Ejercicios | Comprobaciones |
| --- | --- | ---: |
| 01 · DuckDB avanzado | Generar calendario de cuatro días; Conciliar Parquet y JSON importados | 2 |
| 02 · El problema de las funciones ventana | Total de segmento sin perder detalle; Contraste con agregación | 2 |
| 03 · ROW_NUMBER, RANK y DENSE_RANK | Empates y desempates; Dos posiciones por segmento con empates; Marcar versiones contradictorias antes de elegir vigente; Stock vigente sin arbitrar conflictos | 4 |
| 04 · LAG y LEAD | Detección de cambios (sin reaparición ficticia); Intervalos de vigencia sobre cambios reales | 2 |
| 05 · Acumulados y medias móviles | Acumulado y media de dos observaciones; Media del día y del día anterior | 2 |
| 06 · EXPLAIN y EXPLAIN ANALYZE | Consulta filtrada y agregada; Mismo filtro expresado con módulo | 2 |
| 07 · Índices | Búsqueda puntual antes de indexar; Búsqueda puntual después de indexar | 2 |
| 08 · Proyecto de cohortes y retención | Matriz larga de retención; Matriz de cohortes para visualizar | 2 |

## Qué se comprobó

- Parquet y JSON: ambas recargas contienen las 11 versiones originales y 73.675 centavos. Además se cotejaron todas las filas con EXCEPT ALL en ambas direcciones. La consulta HTTPS opcional al archivo público de DuckDB devolvió 9 filas en la prueba del 24/12/2026 (sujeto a cambios de la fuente).
- Los rankings separan empates legítimos de criterios de desempate. P009 tiene dos versiones contradictorias en la misma fecha: se marca y se excluye del cálculo de stock, no se elige un importe arbitrario.
- LAG identifica seis cambios o estados iniciales de tres pedidos. LEAD determina intervalos de vigencia semiabiertos: desde inclusivo, hasta exclusivo, NULL para el vigente. Es un laboratorio de historial por importe, no una implementación de SCD productiva.
- ROWS toma las dos últimas observaciones; RANGE toma el día actual y el previo. El día 24/12 las medias son 250 y 300 respectivamente porque no existe una medición del 23.
- EXPLAIN y EXPLAIN ANALYZE permiten comparar cardinalidades y operadores. En 100.000 filas, las consultas de agregado devolvieron las mismas 10.000 filas consideradas y 49.998.000.000 centavos. En la búsqueda puntual, DuckDB 2.0.1 mostró un escaneo secuencial antes del índice y un Index Scan después. La consulta devuelve el mismo registro; no se proclama una mejora temporal universal.
- DuckDB utiliza índices ART y zonemaps; no deben confundirse con B-tree de PostgreSQL. Un índice adicional consume recursos y puede perjudicar las escrituras.

## Proyecto · Retención mensual con cohortes

Una persona pertenece a su cohorte de primera actividad observada. Se agrupa una vez por cliente y mes, evitando contar dos compras del mismo cliente como dos clientes. La fecha de corte es el **1 de abril de 2026 excluido**; se considera completo diciembre–marzo. La tasa se mide sobre clientes iniciales de cada cohorte, no sobre la actividad del mes anterior.

| Cohorte | Clientes | M0 | M1 | M2 | M3 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dic 2025 | 1 | 100% | 0% | 0% | 0% |
| Ene 2026 | 3 | 100% | 33,33% | 66,67% | — |
| Feb 2026 | 2 | 100% | 50% | — | — |
| Mar 2026 | 1 | 100% | — | — | — |

La cohorte de enero recupera clientes en marzo, por eso no necesariamente disminuye todos los meses. Un 0% representa un período completo sin actividad; el guion es un mes todavía no observable y se guarda como NULL. El notebook visualiza esta matriz con colores. En datos reales, comprobar cobertura histórica y completitud de los períodos antes de inferir abandono.

## Validación

Las 18 consultas del script y las celdas del cuaderno se ejecutaron con DuckDB 2.0.1 localmente; también se ejecutó el SQL autónomo, se generó la matriz HTML y se probó HTTP opcional. No se inició una sesión de Google Colab.

Documentación: [ventanas](https://duckdb.org/docs/current/sql/functions/window_functions), [Parquet HTTPS](https://duckdb.org/docs/current/guides/network_cloud_storage/http_import), [EXPLAIN ANALYZE](https://duckdb.org/docs/current/guides/meta/explain_analyze), [índices](https://duckdb.org/docs/current/guides/performance/indexing).

**Siguiente módulo:** Python para ingeniería de datos (Pandas, APIs, logging y pipelines).
