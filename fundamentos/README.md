# Fundamentos de ingeniería de datos

Ejercicios resueltos en el orden de la [ruta de BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento). El código y los datos son propios; cada práctica enlaza su consigna pública o la lección que la inspira. Esta carpeta no es un registro de finalización del curso ni reproduce todos sus cuestionarios interactivos.

| Bloque | Fuente | Resolución |
| --- | --- | --- |
| Oficio y ciclo del dato | [Lección y ejercicios](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/introduccion-ingenieria/que-hace-ingeniero-datos?tab=ejercicios) | [Python](01_oficio_y_ciclo.py) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/01_oficio_y_ciclo.ipynb) |
| Terminal, rutas y archivos | [Lección y ejercicios](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/tu-ordenador/crear-mover-copiar-borrar?tab=ejercicios) | [Python](02_archivos_y_terminal.py) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/02_archivos_y_terminal.ipynb) |
| Lógica: gestor de gastos, quiz y agenda | [Lección y ejercicios](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/pensamiento-logico/proyecto-programa-real?tab=ejercicios) | [Python](03_gestor_gastos.py) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/03_gestor_gastos.ipynb) |
| Python: ventas CSV a JSON | [Lección y ejercicios](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/python-desde-cero/proyecto-csv-ventas?tab=ejercicios) | [Python](04_ventas_csv_a_json.py) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/04_ventas_csv_a_json.ipynb) |
| Git: ramas, integración y checklist | [Lección y ejercicios](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/git-equipo/proyecto-colaborar-repo?tab=ejercicios) | [Python](05_git_en_equipo.py) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/17cb3b84bde37cb5c5540c223304298b32ff4c8c/fundamentos/05_git_en_equipo.ipynb) |

- **01–02:** respuestas representativas y prácticas de archivos con datos ficticios, sin cambiar tu equipo ni tu cron.
- **03:** calentamiento, gestor de gastos, quiz y agenda. Los menús se prueban con entradas simuladas.
- **04:** total de electrónica, ranking, reporte por categoría y validación de archivos. Los errores de fila se registran sin tirar abajo el procesamiento.
- **05:** simulación secuencial y paralela de ramas con Git y una guía de ingreso al equipo. No se crean PRs ni se modifica `main` en GitHub.
- **06:** [33 consignas de Fundamentos de datos, resueltas en orden](modulo_06/README.md). Documentación, Python y Colab.
- **07:** [Docker y contenedores, lecciones 01–08](modulo_07/README.md). Prácticas propias en Python y Colab: conciliación, Dockerfile, Compose, redes, auditoría persistente y ETL de pedidos con PostgreSQL.

- **08:** [SQL — 12 lecciones, 27 comprobaciones](modulo_08/README.md). Consultas SQL, Python y Colab; conciliación por clave, NULLs, fechas y DuckDB.

- **09:** [SQL analítico avanzado — 8 lecciones, 18 comprobaciones](modulo_09/README.md). Ventanas, historial, optimización, Parquet/JSON y proyecto de cohortes.

- **10:** [Python para ingeniería de datos — 7 lecciones, 17 comprobaciones](modulo_10/README.md). Pandas, APIs, reintentos, normalización, Parquet, ETL y bitácora.

- **11:** [Calidad de datos y testing de pipelines — 10 lecciones, 28 pruebas](modulo_11/README.md). Contratos, cuarentena, conciliación, frescura, datos personales, publicación controlada y pruebas de regresión.

Ejecutá, por ejemplo, `python fundamentos/04_ventas_csv_a_json.py` desde la raíz, o abrí el notebook correspondiente en Colab. Las cinco parejas se probaron y produjeron la misma salida. El bloque 05 requiere Git.

## Práctica adicional: pedidos

Los ejercicios previos son propios y complementarios, no consignas oficiales: [guía de pedidos](../docs/guia.md), [scripts](../scripts/) y [notebooks](../notebooks/). Los casos incluyen duplicados, IDs vacíos, conciliación y diferencias entre origen y destino.

## Proyectos integradores con datos reales

Aplicación práctica de ingesta, modelado, validación y visualización. Estos son los tableros interactivos de los tres proyectos:

- 🚍 **SUBE:** [Tablero de movilidad](https://sube-movilidad-gp.streamlit.app/) — Python, SQL, PostgreSQL, Streamlit y Plotly.
- 🚢 **Cruceros:** [Tablero del Caribe y Bahamas](https://datastudio.google.com/reporting/c457f0d3-7cd5-4ee7-a2e4-c40496726802/page/1K2FG) · [Mediterráneo](https://datastudio.google.com/reporting/c457f0d3-7cd5-4ee7-a2e4-c40496726802/page/p_lzwq9r8iae) · **Móvil:** [Caribe](https://datastudio.google.com/reporting/d75126d6-0ac0-4a87-b692-9b612631ef13/page/Zj3FG) · [Mediterráneo](https://datastudio.google.com/reporting/d75126d6-0ac0-4a87-b692-9b612631ef13/page/p_oy2fnvfkae) — Python, dbt Core, PostgreSQL y Looker Studio.
- 🪙 **Cripto:** [Tablero de mercado y economía](https://datastudio.google.com/reporting/7a866daf-50cb-4814-bca5-2310cc75906e/page/nc3FG) · [Versión móvil](https://datastudio.google.com/reporting/7422d9c9-86ef-4d1c-bc8f-c88651281a04/page/nc3FG) — Python, DuckDB, PyArrow, Parquet, PostgreSQL y Looker Studio.
