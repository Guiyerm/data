![Guillermo Pintos, Data Engineer. Ingesta, calidad y entrega de datos.](assets/portada-datos.svg)

# Portfolio de ingeniería de datos

**Ingeniería de datos en banca · SQL · ETL/ELT · Calidad de datos**

[![Ver el proyecto](assets/boton-proyecto.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/docs/guia.md) [![Ver prácticas](assets/boton-practicas.svg)](#modulos) [![LinkedIn](assets/boton-linkedin.svg)](https://www.linkedin.com/in/guillermo-pintos)

[Ver fechas de actividad](#actividad)

## Proyectos con datos reales

Tableros interactivos de acceso público. Cada proyecto parte de una fuente real, transforma los datos en capas analíticas y entrega indicadores para responder preguntas concretas.

| Proyecto | Preguntas que responde | Ver tablero |
| --- | --- | --- |
| **SUBE · Movilidad urbana** | ¿Cómo evoluciona la demanda de transporte? ¿Qué servicios concentran los usos? ¿Cómo cambian los patrones por día, región y tipo de transporte? | [Abrir Streamlit](https://sube-movilidad-gp.streamlit.app/) |
| **Cruceros · Inteligencia de turismo** | ¿Qué itinerarios, puertos y navieras concentran la oferta? ¿Cómo comparar tarifas iniciales por noche, destino y duración? | [Caribe y Bahamas](https://datastudio.google.com/reporting/c457f0d3-7cd5-4ee7-a2e4-c40496726802/page/1K2FG) · [Mediterráneo](https://datastudio.google.com/reporting/c457f0d3-7cd5-4ee7-a2e4-c40496726802/page/p_lzwq9r8iae) · **Móvil:** [Caribe](https://datastudio.google.com/reporting/d75126d6-0ac0-4a87-b692-9b612631ef13/page/Zj3FG) · [Mediterráneo](https://datastudio.google.com/reporting/d75126d6-0ac0-4a87-b692-9b612631ef13/page/p_oy2fnvfkae) |
| **Cripto · Mercado y contexto económico** | ¿Cómo varían los precios y costos entre exchanges y redes? ¿Qué brecha tienen las stablecoins frente al dólar y cómo se relacionan los datos de Bitcoin con indicadores económicos? | [Abrir Looker Studio](https://datastudio.google.com/reporting/7a866daf-50cb-4814-bca5-2310cc75906e/page/nc3FG) · [Versión móvil](https://datastudio.google.com/reporting/7422d9c9-86ef-4d1c-bc8f-c88651281a04/page/nc3FG) |

### Herramientas por proyecto

| Proyecto | Ingesta y transformación | Almacenamiento | Visualización |
| --- | --- | --- | --- |
| **SUBE** | Python, SQL, CSV, GitHub Actions (validación) | PostgreSQL (Neon) | Streamlit, Plotly |
| **Cruceros** | Python, Requests, SQL, dbt Core, GitHub Actions (validación) | PostgreSQL (Neon), almacenamiento de JSON | Looker Studio |
| **Cripto** | Python, Requests, DuckDB, PyArrow, SQL, GitHub Actions (validación) | Parquet, PostgreSQL (Neon), almacenamiento de objetos | Looker Studio |

En los tres proyectos utilicé DBeaver y Git/GitHub. Apliqué una arquitectura de capas, conciliación por clave, controles de calidad, separación de ambientes y trazabilidad de ejecución. Los tableros son de consulta; los controles internos no se exponen al usuario final.

Las tarifas de cruceros son referencias de oferta y no ventas; los usos de SUBE no representan pasajeros únicos; el tablero cripto es analítico y no brinda asesoramiento financiero.

## ![](assets/seccion-01.svg) Sobre mí

Trabajo como Data Engineer en el sector bancario. Desarrollo y mantengo flujos de datos, investigo incidentes de carga y valido que los datos coincidan entre origen y destino antes de que se usen en reportes. Me interesa especialmente detectar cuándo dos cargas tienen el mismo total, pero no contienen los mismos registros.

## ![](assets/seccion-02.svg) Mi stack

| Área | Herramientas y experiencia |
| --- | --- |
| SQL y procesamiento | SQL, Impala, Hive, Cloudera CDP |
| Ingesta y orquestación | Apache NiFi, Apache Airflow, Python para DAGs en producción, ETL/ELT |
| Almacenamiento y catálogo | HDFS, Parquet, Apache Kudu, Apache Atlas |
| Calidad y desarrollo | Conciliación, validación de claves y duplicados, Git y GitLab |
| Práctica | Docker, PySpark y Google Colab |

## ![](assets/seccion-03.svg) Bitácora de práctica

Uso este repo para mi práctica diaria, siguiendo la [ruta de BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento). Los ejercicios viven en la [rama de estudios](https://github.com/Guiyerm/data/tree/estudio/sesion-02), separada de esta portada.

<a name="modulos"></a>

Abrí un módulo para ver qué ejercicios están resueltos. Los módulos 01 a 05 muestran las prácticas publicadas hasta ahora; el módulo 06 incluye las 33 consignas públicas.

<details>

<summary><strong>01 · Introducción a la ingeniería de datos</strong></summary>

- Roles de ingeniería, análisis y ciencia de datos
- Etapas del ciclo del dato y dónde investigar un problema

[![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/01_oficio_y_ciclo.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/01_oficio_y_ciclo.ipynb)

</details>

<details>

<summary><strong>02 · Tu ordenador como herramienta</strong></summary>

- Crear una estructura de proyecto y respaldar archivos
- Ordenar y limpiar archivos temporales
- Leer un cron simulado
- Contar registros de un CSV sin el encabezado

[![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/02_archivos_y_terminal.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/02_archivos_y_terminal.ipynb)

</details>

<details>

<summary><strong>03 · Pensamiento lógico y programación</strong></summary>

- Resumen de gastos por categoría
- Gestor de gastos por consola
- Quiz de opción múltiple
- Agenda de contactos

[![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/03_gestor_gastos.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/03_gestor_gastos.ipynb)

</details>

<details>

<summary><strong>04 · Python desde cero</strong></summary>

- Leer ventas de un CSV y exportar un reporte JSON
- Calcular el total de una categoría y el ranking de clientes
- Desglosar ventas por categoría
- Validar filas y registrar los rechazos

[![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/04_ventas_csv_a_json.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/04_ventas_csv_a_json.ipynb)

</details>

<details>

<summary><strong>05 · Git en equipo y flujo profesional</strong></summary>

- Crear e integrar ramas de forma secuencial
- Simular dos ramas en paralelo e inspeccionar el historial
- Preparar un checklist de ingreso a un equipo

[![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/05_git_en_equipo.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/05_git_en_equipo.ipynb)

</details>

<details>

<summary><strong>06 · Fundamentos de datos · 33 ejercicios</strong></summary>

Abrí una lección para ver sus ejercicios. También podés ir al [índice completo del módulo](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/README.md).

<details>

<summary><strong>1. Dato, información y decisión · 4</strong></summary>

- Clasificación del ejemplo de la cafetería
- Tipos primitivos
- Temperaturas y decisión
- Nulos, vacíos y datos presentes

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/01_dato_informacion_y_decision.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/01_dato_informacion_y_decision.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/01_dato_informacion_y_decision.ipynb)

</details>

<details>

<summary><strong>2. Almacenamiento, tamaños y paralelismo · 4</strong></summary>

- Problemas y eras
- Orden cronológico
- Estimación de tamaños
- Carga secuencial y paralela

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/02_historia_y_tamano.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/02_historia_y_tamano.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/02_historia_y_tamano.ipynb)

</details>

<details>

<summary><strong>3. Tipos de datos y campos opcionales · 4</strong></summary>

- Clasificar datos del delivery
- Aplanar películas
- Importes opcionales
- Detectar campos defectuosos

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/03_tipos_y_json.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/03_tipos_y_json.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/03_tipos_y_json.ipynb)

</details>

<details>

<summary><strong>4. CSV, JSON y JSONL · 4</strong></summary>

- Separador y decimal regional
- JSON anidado a CSV plano
- JSONL por línea
- Calidad del CSV

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/04_csv_json_y_jsonl.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/04_csv_json_y_jsonl.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/04_csv_json_y_jsonl.ipynb)

</details>

<details>

<summary><strong>5. Parquet: conversión, metadatos y proyección · 5</strong></summary>

- Columnas imprescindibles
- De CSV a Parquet
- Metadatos
- Facturación por producto
- Una columna, mismo total

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/05_parquet.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/05_parquet.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/05_parquet.ipynb)

</details>

<details>

<summary><strong>6. Bases de datos, relaciones y concurrencia · 5</strong></summary>

- Familias de bases
- Archivo o base
- Modelo de biblioteca
- Carrera sin atomicidad
- Comprobación y descuento indivisibles

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/06_bases_y_concurrencia.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/06_bases_y_concurrencia.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/06_bases_y_concurrencia.ipynb)

</details>

<details>

<summary><strong>7. Deduplicación, ETL y zonas de datos · 4</strong></summary>

- Duplicados de reejecución
- Reservas del día
- Raw, procesado y final
- Validación sin cortar el lote

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/07_viaje_del_dato.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/07_viaje_del_dato.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/07_viaje_del_dato.ipynb)

</details>

<details>

<summary><strong>8. Roles y organización de un equipo de datos · 3</strong></summary>

- Asignar responsabilidades
- Diseñar dos equipos
- Centralizado, embebido o híbrido

[Ver resolución](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/08_equipo_de_datos.md)

</details>

</details>

<details>

<summary><strong>07 · Docker y contenedores · lecciones 01–08</strong></summary>

- Fijé el resultado esperado de una conciliación de pedidos ficticios.
- Preparé el chequeo del motor de Docker y una ejecución con los archivos de entrada en solo lectura.
- Separé los CSV del código para usar la misma imagen con distintos lotes.
- El caso de prueba tiene **4 filas de cada lado**, pero encuentra pedidos faltantes y sobrantes.

[Ver guía y comandos](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/README.md) · [Dockerfile](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/Dockerfile) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/conciliar_en_docker.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/c44d89c03b56e064b1563c965e9c4079c6d81fd8/fundamentos/modulo_07/conciliar_en_docker.ipynb)

El cuaderno ejecuta solo el control en Python; los comandos Docker se hacen en un equipo con el motor instalado.

### Ejercicios 05 y 06 · Compose, redes y volúmenes

- **05 · Compose:** conecté la práctica Python a PostgreSQL por nombre de servicio y preparé un chequeo de disponibilidad.
- **06 · Redes y volúmenes:** registré una auditoría por lote sin duplicados y preparé la prueba para comprobar que el registro sobrevive al recrear PostgreSQL.

[Ver guía y Compose](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/compose/README.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/compose/auditar_lotes.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/e0b61c1383a65997dd6034479bf0cd06d0586832/fundamentos/modulo_07/compose/auditar_lotes.ipynb)

El cuaderno prueba el flujo con SQLite. Docker Compose y PostgreSQL quedan para ejecutar localmente.

### Ejercicios 07 y 08 · Servicios de datos y ETL de pedidos

- **07 · Docker para datos:** preparé PostgreSQL con una tabla inicial y un control de disponibilidad.
- **08 · Proyecto ETL:** cargué pedidos ficticios, separé errores y comprobé que repetir el lote no duplica registros. La prueba con SQLite cargó **3 pedidos**, informó **4 rechazos** y no agregó filas en la segunda corrida.

[Ver guía y comandos](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/etl/README.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_07/etl/etl_pedidos.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/92c91c537dc898a2f59d86064eafda73a12be9ee/fundamentos/modulo_07/etl/etl_pedidos.ipynb)

Probé la lógica del script y el cuaderno con SQLite. La ejecución de Compose con PostgreSQL y pgAdmin queda para un equipo con Docker.

</details>

<details>

<summary><strong>08 · SQL · 12 lecciones y 27 comprobaciones</strong></summary>

Laboratorio con DuckDB, conectado al caso ficticio de pedidos del módulo anterior.

- **01–03 · Consultas y filtros:** entorno analítico, selección, condiciones, orden y límites.
- **04–05 · Agregaciones y calidad:** conteos, importes, agrupación y detección de duplicados.
- **06–08 · Cruces y conciliación:** INNER/LEFT/FULL JOIN, anti-joins, self-join, CROSS JOIN, subconsultas y CTEs.
- **09–12 · Operaciones y entorno:** escrituras aisladas, NULLs, rangos de timestamps, CSV con esquema explícito y persistencia local.

**Caso de prueba:** origen y destino contienen 3 pedidos y 20.000 centavos cada uno. La conciliación detecta que falta P002 y sobra P009.

[Ver guía y resultados](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_08/README.md) · [Consultas SQL](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_08/consultas.sql) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_08/practica_sql.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/c97d74e1dbb5fa09e898c425b3d4b9c66c5b61ea/fundamentos/modulo_08/practica_sql.ipynb)

Las 27 comprobaciones del script y las celdas del cuaderno pasaron con DuckDB local. El laboratorio utiliza datos ficticios.

</details>

<details>

<summary><strong>09 · SQL analítico avanzado · 8 lecciones y 18 comprobaciones</strong></summary>

- **01–03 · Motor y ventanas:** DuckDB con Parquet/JSON, series temporales, ROW_NUMBER, RANK y DENSE_RANK.
- **04–05 · Historización:** cambios reales con LAG, vigencias con LEAD, acumulados y medias móviles con ROWS/RANGE.
- **06–07 · Optimización:** planes EXPLAIN y EXPLAIN ANALYZE, comparación del escaneo secuencial y del índice ART en una búsqueda puntual.
- **08 · Proyecto de cohortes:** retención por primera actividad, deduplicación cliente-mes, reactivaciones y períodos futuros no observables.

**Resultado:** en la cohorte ficticia de enero (3 clientes), la retención es 100% en M0, 33,33% en M1 y 66,67% en M2. La matriz distingue períodos con cero actividad de los que aún no se pueden medir.

[Ver guía y matriz](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_09/README.md) · [Consultas SQL](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_09/consultas.sql) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_09/practica_sql_avanzado.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/d726c49a3d5a205c8514d9c752893144a897e49b/fundamentos/modulo_09/practica_sql_avanzado.ipynb)

18 comprobaciones aprobadas en DuckDB local; lectura HTTPS pública probada como ejercicio adicional.

</details>

<details>

<summary><strong>10 · Python para ingeniería de datos · 7 lecciones y 17 comprobaciones</strong></summary>

- **01–03 · Ingesta:** Pandas, tipos y lectura por bloques, API REST paginada con reintentos, JSON y huella SHA-256.
- **04–06 · Transformación y carga:** normalización, rechazos, deduplicación, métricas por moneda y publicación idempotente en Parquet.
- **07 · Proyecto ETL:** conciliación y bitácora de ejecución; bloqueo de publicación ante conflictos.

**Caso práctico:** 7 observaciones recibidas, 4 claves válidas, 2 rechazos y 1 copia exacta. El reproceso no duplica datos.

[Ver guía y resultados](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_10/README.md) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_10/practica_python_datos.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/bfa0be659ad4e4ee51cb0fe49f91a93df247e4ab/fundamentos/modulo_10/practica_python_datos.ipynb)

17 comprobaciones aprobadas en Python y en las celdas del notebook ejecutadas localmente. API simulada y datos ficticios.

</details>

<details>

<summary><strong>11 · Calidad de datos y testing de pipelines · 10 lecciones y 28 pruebas</strong></summary>

- **01–04 · Calidad y contratos:** dimensiones, esquema, reglas de negocio, claves duplicadas y cuarentena.
- **05–07 · Controles:** conciliación por clave, cobertura, frescura y protección de datos.
- **08–10 · Testing:** quality gate, alertas simuladas, publicación transaccional, replay y rollback. Extensión opcional con Great Expectations.

**Caso práctico:** 3 pedidos válidos por ARS 380; al reprocesar no se agregan filas. Un lote defectuoso de 10 registros con 7 rechazos se bloquea sin cambiar el datamart.

[Ver guía y resultados](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_11/README.md) · [Suite de pruebas](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_11/test_calidad.py) · [Ejemplo Great Expectations](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_11/ejemplo_gx.py) · [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_11/practica_calidad.py) [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/abf76f91dbc70484011617353641a727d0f6ac42/fundamentos/modulo_11/practica_calidad.ipynb)

28 pruebas superadas con unittest y notebook local. Great Expectations y pytest son extensiones opcionales no ejecutadas.

</details>

**Próximo:** módulo 12, Data Warehouse y modelado dimensional.

<a name="actividad"></a>

## Actividad de estudio

Fechas de carga en **hora de Argentina**. La bitácora resume los hitos de la rama de estudios; no cuenta cambios de diseño del portfolio.

| Fecha | Qué se subió |
| --- | --- |
| **26/12/26** | Sumé los módulos 10 (Python para ingeniería) y 11 (calidad y testing), con 17 lecciones, 45 comprobaciones y notebooks para Colab. |
| **24/12/26** | Publiqué los módulos SQL (12 lecciones, 27 comprobaciones) y SQL analítico avanzado (8 lecciones, 18 comprobaciones), con historial de pedidos y proyecto de cohortes. |
| **21/12/26** | Completé las prácticas 07 y 08 de Docker: servicios de datos y ETL de pedidos con validación, rechazos y reejecución. |
| **19/12/26** | Sumé las prácticas 05 y 06 de Docker: Compose, red interna y auditoría persistente. |
| **18/12/26** | Agregué la práctica de conciliación con Docker: Python, Colab y Dockerfile. |
| **15/12/26** | Prácticas de calidad y conciliación de pedidos. Resoluciones de los módulos 01 a 05 y los 33 ejercicios del módulo 06. |
| **14/12/26** | Primera sesión: cómo viaja el dato y cómo detectar códigos de pedido repetidos en un CSV. |

## ![](assets/seccion-04.svg) Proyecto propio: calidad de datos en pedidos

Una tienda ficticia necesita saber si puede confiar en su carga diaria de pedidos. El proyecto empieza leyendo un CSV y termina comparando los códigos de origen y destino.

| Práctica | Qué comprueba | Ejecutar o leer |
| --- | --- | --- |
| Pedidos repetidos y Git | Leer un CSV, detectar códigos duplicados, comparar importes y revisar cambios antes de un commit. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/practicar_pedidos_y_git.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/448daad877777c5c89fa32d97791551434857205/notebooks/02_pedidos_y_git.ipynb) |
| Calidad de IDs | Distinguir una fila vacía de un pedido sin identificador. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/validar_ids_pedidos.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/ca67c351b444394685c2b2643a97d8e9e0209cad/notebooks/03_ids_de_pedidos.ipynb) |
| Conciliación de filas | Explicar cuántas filas entraron, cuántas tienen problemas y si cierran los totales. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/conciliar_pedidos.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/1e18cb6663aeac14315ff3143dd2c25e56a0edf4/notebooks/04_conciliacion_de_pedidos.ipynb) |
| Origen vs. destino | Detectar faltantes y duplicados aunque el número de filas coincida. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/comparar_origen_destino.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/f120bcfc89a75b06d582daca3f44bdf2f6bf74a8/notebooks/05_origen_y_destino.ipynb) |

![Control de pedidos: las 3 filas de origen y destino coinciden en cantidad, pero falta P003 y se repite P002.](assets/control-en-pedidos.svg)

> **El mismo total puede ocultar una carga incorrecta.** Origen y destino tienen 3 filas. El control detecta que falta `P003` y que sobra una copia de `P002`.

Desde la rama `estudio/sesion-02`, en la raíz del repositorio:

```bash
python scripts/comparar_origen_destino.py
```

Abrí **Colab** desde la tabla para ejecutar el ejemplo en el navegador, o consultá la [guía del proyecto](https://github.com/Guiyerm/data/blob/estudio/sesion-02/docs/guia.md) para hacerlo en tu equipo. Los ejemplos usan datos ficticios: no incluyen información ni código de clientes o empleadores.
