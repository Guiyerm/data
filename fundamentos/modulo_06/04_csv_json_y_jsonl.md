# CSV, JSON y JSONL

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/csv-json-profundidad?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Separador y decimal regional

Leer con `delimiter=';'`, convertir los decimales con coma y multiplicar precio por cantidad. La muestra da **1.671,00**.

### 2. JSON anidado a CSV plano

Las columnas son nombre, precio, RAM, disco y primera etiqueta. `None` se escribe vacío; un disco de 0 conserva el `0` en el CSV.

### 3. JSONL por línea

La muestra tiene **10 eventos, 6 compras, 5 compras con importe, 416,49 en total y 5 usuarios**. Parsear una línea por vez y no contar al evento de error como usuario.

### 4. Calidad del CSV

Verificar número de campos antes de acceder por índice. Detectar nombre ausente y edad no convertible. La muestra queda con 2 válidas y 4 rechazadas.

Prueba ejecutable: [Python](04_csv_json_y_jsonl.py) · [Notebook](04_csv_json_y_jsonl.ipynb).
