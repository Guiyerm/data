# Almacenamiento, tamaños y paralelismo

[Consignas públicas del curso](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/fundamentos/historia-almacenar-datos?tab=ejercicios). Resolución propia; no se registra avance en la plataforma.

### 1. Problemas y eras

En el orden de la página: nube, discos duros, tarjetas perforadas, sistemas distribuidos, cintas magnéticas, modelo relacional/SQL.

### 2. Orden cronológico

Tarjetas → cintas → discos → modelo relacional/SQL → sistemas distribuidos → nube. Es la secuencia didáctica del ejercicio, no una lista de fechas de desaparición.

### 3. Estimación de tamaños

Con 1 carácter = 1 byte y unidades binarias: clientes **190,73 MiB**; pedidos **2,55 GiB**; eventos **99,59 TiB**. Son estimaciones sin compresión ni encabezados.

### 4. Carga secuencial y paralela

1.000 cajas a 0,001 s: **1 s** secuencial. Con diez personas, 100 cajas por persona y **0,1 s** en paralelo: mejora ideal de **10×**, ignorando coordinación.

Prueba ejecutable: [Python](02_historia_y_tamano.py) · [Notebook](02_historia_y_tamano.ipynb).
