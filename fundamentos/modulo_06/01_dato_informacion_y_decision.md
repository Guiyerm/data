# Dato, información y decisión

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/que-son-los-datos?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Clasificación del ejemplo de la cafetería

En el orden de las tarjetas: **dato, información, decisión, dato, información, decisión**. Los dos números sueltos no dicen qué se midió; las dos métricas tienen contexto; subir precios y sumar personal son acciones.

### 2. Tipos primitivos

ID y cantidad: enteros; cliente y fecha sin convertir: texto; importe: decimal; primera compra: booleano; descuento ausente: nulo. El formato ISO del texto no lo convierte por sí solo en fecha.

### 3. Temperaturas y decisión

**A: a**, última lectura 9,1 y en ascenso. **B: b**, las seis exceden 8 °C, pero la última es menor que la primera: alerta. **C hipotético: c**, termina en 8,5 y sube. La regla depende de la última lectura y la dirección, no del número de lecturas fuera de rango.

### 4. Nulos, vacíos y datos presentes

Orden: **nulo, vacío, presente, nulo, vacío, presente**. No confundir `None` con `""` ni con cero. El caso de direcciones presentes del ejercicio no verifica entregabilidad.

Prueba ejecutable: [Python](01_dato_informacion_y_decision.py) · [Notebook](01_dato_informacion_y_decision.ipynb).
