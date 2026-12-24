# 08 · SQL — laboratorio de ingeniería de datos

Prácticas propias en el orden de las 12 lecciones de [BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/sql). No son una reproducción del banco de ejercicios del sitio ni marcan progreso allí.

## Caso de estudio

Reutilizamos los tres pedidos válidos del [ETL anterior](../modulo_07/etl/README.md), con clientes ficticios añadidos para los cruces. El destino simula una carga incorrecta: reemplaza P002 por P009 sin cambiar el importe.

| Origen | Centavos | Destino | Centavos |
| --- | ---: | --- | ---: |
| P001 | 10050 | P001 | 10050 |
| P002 | 2525 | P009 | 2525 |
| P004 | 7425 | P004 | 7425 |
| **3 pedidos** | **20000** | **3 pedidos** | **20000** |

Las tablas de prueba son exclusivamente ficticias. El laboratorio no se conecta al banco ni a una base de producción.

## Ejecución

En Windows, desde la raíz de la rama de estudios:

```powershell
cd fundamentos/modulo_08
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe practica_sql.py
```

En Linux o macOS, sustituí `.venv\Scripts\python.exe` por `.venv/bin/python`.

- [Python con comprobaciones automáticas](practica_sql.py)
- [Notebook para Google Colab](practica_sql.ipynb): independiente de archivos externos, con una sección por lección y celdas ejecutables; abrir en Colab y ejecutar todas las celdas.
- [Consultas SQL completas](consultas.sql): cargar **solo en una base DuckDB vacía de práctica**. Incluye la preparación y las lecciones 01–11; la 12 utiliza archivos temporales desde Python.
- [Documentación oficial DuckDB](https://duckdb.org/docs/stable/clients/python/overview)

## Ejercicios en orden

| Lección | Prácticas | Cantidad |
| --- | --- | ---: |
| 01 · Laboratorio DuckDB | Comprobar el lote de origen; Calcular importes exactos | 2 |
| 02 · SELECT, FROM y WHERE | Pedidos del día con importe mínimo de $50; Combinar condiciones con paréntesis | 2 |
| 03 · Orden, límite y filtros | Dos pedidos mayores, con desempate; Rango inclusivo, IN y LIKE; Categorías únicas de catálogo | 3 |
| 04 · Agregaciones | Conteo, suma, promedio, mínimo y máximo; Totales iguales en ambas etapas | 2 |
| 05 · GROUP BY y HAVING | Resumen diario; Duplicado del lote de control | 2 |
| 06 · INNER y LEFT JOIN | Clientes conocidos; Pedidos con y sin cliente | 2 |
| 07 · JOINs múltiples y anti-joins | Cruce de tres tablas; Conciliación de claves; Self-join: pares del mismo segmento; CROSS JOIN de segmentos y días | 4 |
| 08 · Subconsultas y CTEs | Pedidos por encima de la media; Conciliación por clave y contenido | 2 |
| 09 · CREATE, INSERT, UPDATE y DELETE | Escrituras con filtros; Datos originales intactos | 2 |
| 10 · NULLs | Medir importes presentes y faltantes; Distinguir nulo y cero | 2 |
| 11 · Fechas sin bugs | Cierre mensual correcto; Demostrar el error de cerrar a medianoche del último día | 2 |
| 12 · DuckDB local y Colab | Validación de la recarga CSV; Comparar filas del CSV | 2 |

## Resultados verificados

- **27 comprobaciones** pasan con DuckDB 2.0.1 en Python; las celdas de código del notebook se ejecutaron localmente con esa versión y pasaron las mismas 27. El archivo SQL se ejecutó completo en una base en memoria, sin errores.
- Filas y suma iguales, pero **P002 falta y P009 sobra**. Primero se controla unicidad: el escenario con duplicación identifica dos ocurrencias de P001.
- LEFT JOIN preserva P004 sin cliente; el INNER JOIN lo excluye.
- En el cierre de diciembre se incluyen E01 y E02, incluso las fracciones del último segundo. El filtro que termina el 31 a las 00:00 pierde E02.
- La exportación CSV y reapertura de la base física preservan 3 pedidos y 20.000 centavos. Los archivos se crean en una carpeta temporal. No se ejecutó el notebook en el servicio de Google Colab; se validó localmente.

## Reto de investigación

Antes de avanzar al módulo 09, pensá cómo distinguir una corrección de importe de un faltante utilizando el FULL JOIN de la lección 08, y qué control harías si el destino tiene varias filas con la misma clave.

**Siguiente:** SQL analítico avanzado (funciones ventana, planes de ejecución y optimización).
