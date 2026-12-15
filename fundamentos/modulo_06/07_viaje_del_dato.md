# Deduplicación, ETL y zonas de datos

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/viaje-de-un-dato?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Duplicados de reejecución

Conservar la primera aparición de cada ID. La muestra va de 7 a 5 registros. Es una regla de la consigna, no una regla universal: si un duplicado trae otro importe conviene reportar el conflicto.

### 2. Reservas del día

Filtrar por fecha antes de validar; rechazar nombre vacío o cantidad no positiva. Quedan 3 mesas (una pequeña, una mediana y una grande) y 2 rechazos del día.

### 3. Raw, procesado y final

Guardar las 6 lecturas sin tocar, separar 4 válidas y 2 descartadas, promediar por sensor y volver a leer el archivo final. Conservar evidencia del descarte.

### 4. Validación sin cortar el lote

Mantener filas válidas y motivos por cada error. Un precio inválido no corta toda la carga; `stock = 0` es válido y el precio debe ser mayor que 0.

Prueba ejecutable: [Python](07_viaje_del_dato.py) · [Notebook](07_viaje_del_dato.ipynb).
