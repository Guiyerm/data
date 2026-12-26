# 11 · Calidad de datos y testing de pipelines

Diez lecciones propias y 28 pruebas automatizadas, inspiradas en el temario público de la [ruta de BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento). No son reproducciones de cuestionarios del sitio ni acreditan la finalización del curso. Usamos un datamart ficticio de pedidos y un reloj de referencia fijo para que los resultados sean reproducibles.

## Ejecutar

Desde la raíz de la rama de estudio, en PowerShell, Linux o macOS con Python 3.10 o superior:

```sh
cd fundamentos/modulo_11
python practica_calidad.py
python -m unittest -v test_calidad
```

- [Práctica Python](practica_calidad.py) · [Cuaderno listo para Colab](practica_calidad.ipynb) · [Abrir en Colab](https://colab.research.google.com/github/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_11/practica_calidad.ipynb) · [Suite de pruebas](test_calidad.py).
- Para Colab: abrir el cuaderno desde GitHub o descargarlo e importarlo en Colab; no requiere clonar el repositorio ni instalar bibliotecas en la práctica principal.
- No se utilizan credenciales, datos reales, bases remotas ni envíos de alertas. La base SQL es SQLite en memoria; al cerrar el proceso desaparece.

## Diez lecciones

| Lección | Consigna de práctica |
| --- | --- |
| 01 · Dimensiones de calidad | Clasificar anomalías; distinguir completitud, exactitud, consistencia, unicidad, validez y oportunidad en diez pedidos. |
| 02 · Contratos de datos | Detectar cambios de estructura y tipos antes de transformar. Agregar casos con columna faltante, extra, nula y booleana. |
| 03 · Reglas de negocio | Validar fechas ISO, moneda, estado, importes en centavos y formato de clave; probar límites válidos e inválidos. |
| 04 · Unicidad y cuarentena | Marcar todas las ocurrencias de claves duplicadas, aunque sean idénticas; conciliar recibidos = válidos + rechazados. |
| 05 · Conciliación origen/destino | Detectar faltantes, sobrantes, diferencias y coincidencias por clave con moneda e importe; abortar si el cruce es ambiguo. |
| 06 · Frescura y cobertura | Validar ventanas de tiempo en UTC, rechazar timestamps futuros y comprobar conteos, listado de claves y totales por moneda. |
| 07 · Protección de datos | Minimizar campos, pseudonimizar el correo mediante HMAC-SHA256 y no exponer identificadores personales en bitácoras. |
| 08 · Quality gate y alertas | Bloquear un lote con rechazos, registro vacío, desfase de fecha o manifiesto inconsistente. Practicar expectativas declarativas con GX (opcional). |
| 09 · Publicación controlada | Publicar de forma atómica, reejecutar sin duplicar y revertir la transacción ante un conflicto de integridad. |
| 10 · Testing de pipelines | Ejecutar 28 pruebas de regresión; resolver el proyecto de lote limpio, reproceso y lote defectuoso. |

### Calidad no es lo mismo que exactitud

Que todos los registros cumplan tipos, restricciones y catálogos no demuestra que los importes sean correctos. Para comprobar exactitud hay que contrastarlos con una referencia confiable e independiente. El manifiesto simulado aquí comprueba cobertura y totales, no prueba que todos los valores individuales sean verdaderos. La conciliación a nivel de clave del ejercicio 05 complementa esos controles.

Los duplicados no se corrigen con DISTINCT ni seleccionando una versión de forma arbitraria. Se mantienen los originales del lote en memoria y se registra la posición y el motivo de rechazo sin copiar datos personales a una zona de auditoría pública. En producción, se necesita acceso restringido al original, un identificador de lote y retención acordada con los responsables.

### Pruebas automatizadas

La suite usa unittest, que viene incluido con Python. Si querés practicar pytest (mismo conjunto de tests):

```sh
python -m pip install pytest
python -m pytest -q test_calidad.py
```

Pruebas de contrato, fronteras de reglas, conciliación, desfase de origen, protección de datos, integración con SQLite, replay y rollback. Se ejecutaron 28 pruebas mediante unittest con Python 3.12.16 y nuevamente desde todas las celdas del cuaderno en un intérprete local. No se inició una sesión real de Colab ni se ejecutó pytest.

### Great Expectations · extensión opcional

[Ejemplo GX](ejemplo_gx.py), escrito para la API descrita en la [guía oficial de GX Core 1.25.0](https://docs.greatexpectations.io/docs/core/introduction/try_gx/). En un entorno virtual separado:

```sh
python -m pip install great_expectations==1.25.0 pandas
python ejemplo_gx.py
```

El ejemplo crea un lote de tres registros y expectativas de unicidad, completitud y rango. Deben fallar las tres. Una **Expectation Suite** agrupa reglas; una **Validation Definition** une esas reglas a un lote, y un **Checkpoint** permite lanzar validaciones y acciones. El ejemplo se limita a validar un lote en memoria y a informar éxitos/fallos, sin persistencia ni envío de mensajes. Código revisado contra esa API y compilado; no se ejecutó porque GX no estaba instalado en el entorno de pruebas base. No forma parte de las 28 pruebas verificadas.

## Proyecto · Datamart de pedidos sin publicar lotes defectuosos

```text
lote original → contrato y reglas → cuarentena / filas válidas
                                        ↓
                        frescura + manifiesto independiente
                                        ↓
                            quality gate → alerta de bloqueo
                                        ↓ si OK
                            minimización y HMAC → transacción
                                        ↓
                                datamart publicado
```

| Escenario | Recibidas | Rechazadas | Estado | Filas escritas |
| --- | ---: | ---: | --- | ---: |
| Lote correcto | 3 | 0 | OK | 3 |
| Repetición del mismo lote | 3 | 0 | OK | 0 |
| Lote defectuoso | 10 | 7 | BLOQUEADO | 0 |

La tasa de validez del lote defectuoso es 30%. No se publica parcialmente aunque contenga tres filas buenas. La partición vigente sigue con tres filas y 38.000 centavos (ARS 380,00). El control transaccional también se probó con una clave ya existente en otra fecha: la operación revierte sin cambiar el stock. El campo `cambios` cuenta filas reescritas, no diferencias exactas por atributo. Esta demo trata cada lote de fecha como una foto completa; no es un SCD productivo ni una política universal de rechazos.

En un DAG real, las reglas críticas deben impedir la escritura a producción; reglas no críticas pueden generar advertencias con umbrales acordados. El log de alerta debe indicar lote, métricas, causa y estado, nunca una fila con datos personales. La pseudonimización no equivale a anonimización: se necesita gestión de secretos, controles de acceso y una estrategia para la rotación de claves.

**Siguiente módulo:** Data Warehouse y modelado dimensional.
