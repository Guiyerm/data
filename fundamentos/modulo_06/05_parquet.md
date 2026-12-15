# Parquet: conversión, metadatos y proyección

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/parquet-formato-columnar?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

Para ejecutar en local, instalá `pandas` y `pyarrow`. Si Colab no trae esas librerías, usá `%pip install pandas pyarrow` en una celda previa.

### 1. Columnas imprescindibles

Facturación por país: `pais`, `importe`. Pedidos por medio de pago: `metodo_pago` si hay una fila por pedido. Ticket mensual: `fecha`, `importe`. Ranking de clientes: `cliente`, `importe`.

### 2. De CSV a Parquet

Generar 50.000 ventas con semilla fija, leer el CSV con pandas y escribir Parquet comprimido. Comparar bytes de los archivos; el tamaño no es una constante universal.

### 3. Metadatos

Abrir solo el pie de archivo con `ParquetFile` para contar filas, columnas y grupos de filas, e inspeccionar su esquema sin leer la tabla.

### 4. Facturación por producto

Proyectar `producto` e `importe` al leer el Parquet. Verificar los totales por producto contra el CSV completo.

### 5. Una columna, mismo total

Leer únicamente `importe` del Parquet y comparar su suma con el CSV. Medir tiempos por separado: dependen del equipo, el motor y la caché.

Prueba ejecutable: [Python](05_parquet.py) · [Notebook](05_parquet.ipynb).
