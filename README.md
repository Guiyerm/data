![Guillermo Pintos, Data Engineer. Ingesta, calidad y entrega de datos.](assets/portada-datos.svg)

# Portfolio de ingeniería de datos

**Ingeniería de datos en banca · SQL · ETL/ELT · Calidad de datos**

[![Ver el proyecto](assets/boton-proyecto.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/docs/guia.md) [![Ver prácticas](assets/boton-practicas.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/README.md) [![LinkedIn](assets/boton-linkedin.svg)](https://www.linkedin.com/in/guillermo-pintos)

## ![](assets/seccion-01.svg) Sobre mí

Trabajo como Data Engineer en el sector bancario. Desarrollo y mantengo flujos de datos, investigo incidentes de carga y valido que los datos coincidan entre origen y destino antes de que se usen en reportes. Me interesa especialmente detectar cuándo dos cargas tienen el mismo total, pero no contienen los mismos registros.

## ![](assets/seccion-02.svg) Mi stack

| Área | Herramientas y experiencia |
| --- | --- |
| SQL y procesamiento | SQL, Impala, Hive, Cloudera CDP |
| Ingesta y orquestación | Apache NiFi, Apache Airflow, ETL/ELT |
| Almacenamiento y catálogo | HDFS, Parquet, Apache Kudu, Apache Atlas |
| Calidad y desarrollo | Conciliación, validación de claves y duplicados, Git y GitLab |
| Práctica | Python, PySpark y Google Colab |

## ![](assets/seccion-03.svg) Bitácora de práctica

Uso este repo para mi práctica diaria. Los ejercicios se guardan en la [rama de estudio](https://github.com/Guiyerm/data/tree/estudio/sesion-02), separada de esta portada. Voy subiendo ejercicios a medida que avanzo en la [ruta de Ingeniería de Datos de BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento). Cada práctica ejecutable queda en **Python (.py)** y **Google Colab (.ipynb)**, con ejemplos y resultados esperados.

### Fundamentos de BigDataStack

[**Ver las resoluciones de los módulos 01 a 05**](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/README.md) en orden, con enlaces a **Python** y **Google Colab**. Incluyen el gestor de gastos, un proceso de ventas de CSV a JSON y una simulación de trabajo en equipo con ramas de Git. Son resoluciones propias de consignas públicas verificadas.

**Nuevo · Módulo 06: Fundamentos de datos.** [Ver los 33 ejercicios resueltos](https://github.com/Guiyerm/data/blob/estudio/sesion-02/fundamentos/modulo_06/README.md), en el orden de las ocho lecciones. Incluye prácticas en Python y Colab, como comparar CSV y Parquet con 50.000 ventas y comprobar el stock con una operación atómica.

## ![](assets/seccion-04.svg) Proyecto actual: calidad de datos en pedidos

Una tienda ficticia necesita saber si puede confiar en su carga diaria de pedidos. El proyecto empieza leyendo un CSV y termina comparando los códigos de origen y destino.

| Práctica | Qué comprueba | Ejecutar o leer |
| --- | --- | --- |
| Pedidos repetidos y Git | Leer un CSV, detectar códigos duplicados, comparar importes y revisar cambios antes de un commit. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/practicar_pedidos_y_git.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/448daad877777c5c89fa32d97791551434857205/notebooks/02_pedidos_y_git.ipynb) |
| Calidad de IDs | Distinguir una fila vacía de un pedido sin identificador. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/validar_ids_pedidos.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/ca67c351b444394685c2b2643a97d8e9e0209cad/notebooks/03_ids_de_pedidos.ipynb) |
| Conciliación de filas | Explicar cuántas filas entraron, cuántas tienen problemas y si cierran los totales. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/conciliar_pedidos.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/1e18cb6663aeac14315ff3143dd2c25e56a0edf4/notebooks/04_conciliacion_de_pedidos.ipynb) |
| Origen vs. destino | Detectar faltantes y duplicados aunque el número de filas coincida. | [![Python](assets/etiqueta-python.svg)](https://github.com/Guiyerm/data/blob/estudio/sesion-02/scripts/comparar_origen_destino.py) · [![Colab](assets/etiqueta-colab.svg)](https://colab.research.google.com/github/Guiyerm/data/blob/f120bcfc89a75b06d582daca3f44bdf2f6bf74a8/notebooks/05_origen_y_destino.ipynb) |

![Control de pedidos: las 3 filas de origen y destino coinciden en cantidad, pero falta P003 y se repite P002.](assets/control-en-pedidos.svg)

> **El mismo total puede ocultar una carga incorrecta.** Origen y destino tienen 3 filas. El control detecta que falta `P003` y que sobra una copia de `P002`.

Desde la rama `estudio/sesion-02`, en la raíz del repositorio:

```bash
python scripts/comparar_origen_destino.py
```

Abrí **Colab** desde la tabla para ejecutar el ejemplo en el navegador, o consultá la [guía del proyecto](https://github.com/Guiyerm/data/blob/estudio/sesion-02/docs/guia.md) para hacerlo en tu equipo. Los ejemplos usan datos ficticios: no incluyen información ni código de clientes o empleadores.
