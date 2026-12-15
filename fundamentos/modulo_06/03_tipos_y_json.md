# Tipos de datos y campos opcionales

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/tipos-estructurados-semi-no?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Clasificar datos del delivery

1 pedidos: estructurado; 2 foto: no estructurado; 3 evento JSON de GPS: semiestructurado; 4 audio: no estructurado; 5 reseña con tres campos fijos: estructurado; 6 log variable: semiestructurado; 7 nómina en planilla: estructurado.

### 2. Aplanar películas

Extraer los cinco campos que pide la actividad. Si falta director o la lista de géneros está vacía, devolver `None` en el campo derivado correspondiente.

### 3. Importes opcionales

Separar presencia de la clave del valor. El cero de la devolución tiene el campo; en la muestra son 4 con importe y 3 sin él. Facturación: 200.

### 4. Detectar campos defectuosos

Distinguir campo ausente, `None` y texto vacío. En la muestra: dos correctos y cuatro con problemas; no se descarta un cero solo por ser falso en un `if`.

Prueba ejecutable: [Python](03_tipos_y_json.py) · [Notebook](03_tipos_y_json.ipynb).
