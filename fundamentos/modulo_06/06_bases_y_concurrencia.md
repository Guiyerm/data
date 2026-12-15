# Bases de datos, relaciones y concurrencia

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/bases-de-datos-conceptual?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Familias de bases

Por orden: **relacional, clave-valor, documentos, grafos, relacional, grafos**. Para fraude, los grafos sirven al análisis de relaciones; no sustituyen al registro transaccional.

### 2. Archivo o base

Orden: **archivo, base, base, base, archivo, archivo**, aplicando la regla simplificada del ejercicio sobre varios escritores o necesidad de datos al instante.

### 3. Modelo de biblioteca

`prestamos` tiene su propia PK, FKs a lector y libro, la fecha y el estado. María: A el 10/01 pendiente, B el 05/01 devuelto, C el 12/01 pendiente; Carlos: B el 08/01 devuelto. María tiene dos activos y B tiene dos préstamos históricos. Un lector puede tener muchos préstamos y un libro puede tener muchos a lo largo del tiempo.

### 4. Carrera sin atomicidad

Ambos leen 1 antes de descontar y autorizan dos cobros. Si ambos descuentan sobre el stock corriente, queda −1. Si sobrescribieran con dos cálculos hechos desde la misma lectura, otro fallo posible sería que figure 0 pese a haber cobrado dos ventas.

### 5. Comprobación y descuento indivisibles

Un único `UPDATE` condicionado a `unidades > 0` cambia una fila para una venta y ninguna para la otra. Se completa una venta; stock final 0. No es necesario bloquear que otros lean.

Prueba ejecutable: [Python](06_bases_y_concurrencia.py) · [Notebook](06_bases_y_concurrencia.ipynb).
