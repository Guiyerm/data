# Módulo 06 · Fundamentos de datos

Resoluciones propias de las **33 consignas públicas de las ocho lecciones** de [Fundamentos de datos en BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/que-son-los-datos), en el orden del curso. Los datos de prueba son ficticios; estas resoluciones no modifican el avance en la plataforma.

| Lección | Consignas | Respuestas | Ejecutar |
| --- | ---: | --- | --- |
| 1. Dato, información y decisión | 4 | [Resolución](01_dato_informacion_y_decision.md) | [Python](01_dato_informacion_y_decision.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/01_dato_informacion_y_decision.ipynb) |
| 2. Almacenamiento, tamaños y paralelismo | 4 | [Resolución](02_historia_y_tamano.md) | [Python](02_historia_y_tamano.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/02_historia_y_tamano.ipynb) |
| 3. Tipos de datos y campos opcionales | 4 | [Resolución](03_tipos_y_json.md) | [Python](03_tipos_y_json.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/03_tipos_y_json.ipynb) |
| 4. CSV, JSON y JSONL | 4 | [Resolución](04_csv_json_y_jsonl.md) | [Python](04_csv_json_y_jsonl.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/04_csv_json_y_jsonl.ipynb) |
| 5. Parquet: conversión, metadatos y proyección | 5 | [Resolución](05_parquet.md) | [Python](05_parquet.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/05_parquet.ipynb) |
| 6. Bases de datos, relaciones y concurrencia | 5 | [Resolución](06_bases_y_concurrencia.md) | [Python](06_bases_y_concurrencia.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/06_bases_y_concurrencia.ipynb) |
| 7. Deduplicación, ETL y zonas de datos | 4 | [Resolución](07_viaje_del_dato.md) | [Python](07_viaje_del_dato.py) · [Colab](https://colab.research.google.com/github/Guiyerm/data/blob/12058e76c9d65e0ebde35d10ed8ec4fad988bd95/fundamentos/modulo_06/07_viaje_del_dato.ipynb) |
| 8. Roles y organización de un equipo de datos | 3 | [Resolución](08_equipo_de_datos.md) | Actividad conceptual |

## Cómo usarlo

- Las lecciones 01 a 07 tienen código y comprobaciones ejecutables. La 08 queda en Markdown porque pide justificar decisiones de diseño, no programar.
- Los scripts 01–04 y 06–07 corren con Python estándar. Parquet requiere pandas y PyArrow. Se ejecutaron los siete scripts y las celdas de sus siete notebooks. El ejercicio Parquet comparó 50.000 filas, leyó metadatos y verificó que el importe total coincidiera con el CSV.
- [Práctica adicional de importes faltantes](01_importes_y_datos_faltantes.ipynb) de la sesión 03. Está separada de las consignas del curso.

**Siguiente módulo de la ruta:** 07, Docker y contenedores. [Índice oficial](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento).
