# 10 · Python para ingeniería de datos

Siete lecciones y 17 comprobaciones propias inspiradas en el temario público de [BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento). Es un laboratorio original, no una copia de sus cuestionarios ni un registro de finalización del curso.

## Ejecutar

Desde la raíz de la rama de estudios:

```powershell
cd fundamentos/modulo_10
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe practica_python_datos.py
```

En Linux/macOS usar `.venv/bin/python`. También se puede ejecutar íntegramente desde el [notebook compatible con Colab](practica_python_datos.ipynb).

- [Código Python](practica_python_datos.py) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_10/practica_python_datos.ipynb) · [Dependencias](requirements.txt).
- No requiere claves, internet para la práctica (salvo instalación), ni bases reales. El directorio temporal se limpia al terminar.
- Los identificadores, importes y estados son ficticios; no son información de ningún empleador.

## Temario y prácticas

| Lección | Ejercicios | Comprobaciones |
| --- | --- | ---: |
| 01 · Pandas y lectura tipada | IDs con ceros, valores nulos, agregación por moneda y CSV por chunks | 4 |
| 02 · APIs REST | GET con timeout, paginación, 429 con Retry-After y 503 persistente | 3 |
| 03 · PRELANDING | JSON canónico y huella SHA-256 del lote | 2 |
| 04 · CUR | Tipos de fechas, importes enteros, IDs y rechazo de filas | 1 |
| 05 · REF y métricas | Duplicados exactos, control de conflictos y agregación en DM | 2 |
| 06 · LOAD | Parquet, recarga de verificación, publicación local e idempotencia | 3 |
| 07 · ETL | Conciliación, bloqueo de publicación ante conflictos y bitácora JSONL | 2 |

## Proyecto integrador: pedidos de turismo

El servicio simulado devuelve dos páginas y primero responde HTTP 429. El cliente espera un segundo (simulado) y completa la extracción con tres llamadas. Un error 503 persistente agota tres intentos. La URL de ejemplo está bajo `.invalid`; jamás se consulta una API real. Con `requests.Session()` se aplicaría el mismo contrato de cliente sobre una API autorizada, adaptando el nombre de los parámetros, esquema, autenticación y límites.

PRELANDING conserva las siete observaciones extraídas en un JSON canónico identificado por SHA-256; no se presenta ese archivo como copia byte a byte de la respuesta HTTP. En producción, se preservarían los cuerpos originales por página y su metadata sin credenciales.

CUR normaliza los campos; un ID vacío y un importe negativo se rechazan. REF elimina una copia exacta conservando cuatro claves válidas. Ante dos contenidos diferentes para la misma clave, el lote queda bloqueado y no se reemplaza el archivo vigente. Se concilia:

**7 observaciones = 4 claves válidas + 2 rechazos + 1 copia exacta.**

| Moneda | Pedidos confirmados | Importe (centavos de esa moneda) |
| --- | ---: | ---: |
| ARS | 1 | 150.000 |
| USD | 2 | 30.000 |

El cuarto pedido válido está pendiente; no se contabiliza como venta confirmada. No se suman ARS y USD.

En el reproceso no se vuelve a escribir el archivo vigente ni el lote RAW. Se agrega una entrada de auditoría por ejecución exitosa. El conflicto posterior conserva el Parquet anterior. El ejemplo usa una foto completa de un único proceso, validada antes de un reemplazo local del archivo; no implementa un UPSERT incremental, transacción distribuida, bloqueo entre procesos ni retención histórica automática. Para producción se requieren asimismo registros de fallos, cuarentena persistente, control de concurrencia y límites de reintentos adaptados al proveedor.

## Validación

Se ejecutaron el script Python y todas las celdas de código del notebook (excepto la celda de instalación, usando dependencias ya instaladas) con Pandas 2.2.3, PyArrow 25.0.1 y Requests 2.34.2. Cada ejecución pasó las 17 comprobaciones. No se inició una sesión de Google Colab ni se llamó a endpoints externos.

Documentación de referencia: [Pandas: tipos](https://pandas.pydata.org/docs/user_guide/basics.html#dtypes), [Requests: timeouts](https://requests.readthedocs.io/en/latest/user/quickstart/#timeouts), [Python logging](https://docs.python.org/3/howto/logging.html), [PyArrow Parquet](https://arrow.apache.org/docs/python/parquet.html).

**Siguiente módulo:** calidad de datos y testing de pipelines.
