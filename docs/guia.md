# Mini proyecto: pedidos de una tienda

Práctica propia para BigDataStack. Todos los datos son ficticios.

- `datos/pedidos.csv`: entrada de ejemplo. Se espera una fila por pedido.
- `scripts/validar_pedidos.py`: detecta códigos repetidos sin cambiar el archivo.
- [Lógica y ejemplos](logica-duplicados.md): pseudocódigo de la práctica.

- [Abrir el notebook en Google Colab](https://colab.research.google.com/github/Guiyerm/data/blob/448daad877777c5c89fa32d97791551434857205/notebooks/02_pedidos_y_git.ipynb): ejecutá la práctica completa desde el navegador.

## Cómo probarlo

Desde la raíz del repositorio, con Python 3 y sin instalar paquetes:

```bash
python scripts/validar_pedidos.py
```

Salida esperada con los datos de ejemplo:

```text
Duplicado en registro 3: P002
```

La numeración empieza en el primer registro de datos, sin contar el encabezado. Si no hay repetidos, el script no imprime nada. Este ejemplo solo controla códigos duplicados; no valida fechas ni importes.

## Leer una fila y revisar un código repetido

`csv.DictReader` usa los encabezados como claves. Por ejemplo, `pedido["id_pedido"]` devuelve `"P001"` para la primera fila del ejemplo. Los campos del CSV se leen como texto, incluso el importe.

Si `P001` aparece con importes distintos ($1.000 y $1.500), el código se repite pero las filas no son idénticas. Conservá ambas y verificá el pedido en el origen antes de decidir qué corregir. El script actual solo avisa que el código está repetido: no compara importes ni borra filas.

## Revisar un cambio con Git

Después de editar esta guía desde la raíz del repositorio:

```bash
git status
git diff -- docs/guia.md
git add docs/guia.md
git diff --staged -- docs/guia.md
```

`git status` muestra qué archivos cambiaron. `git diff` muestra las ediciones que todavía no preparaste con `git add`; `git diff --staged` muestra las que preparaste para el próximo commit. Si corregís una palabra después de `git add`, esa corrección queda en `git diff` hasta que vuelvas a preparar el archivo.

## Práctica completa en dos formatos

Cada práctica ejecutable se guarda en `.py` y `.ipynb`. Para correr localmente los mismos ejercicios del notebook (lectura del CSV, códigos repetidos, comparación de importes y `git diff`), necesitás Python 3 y Git:

```bash
python scripts/practicar_pedidos_y_git.py
```

La parte de Git usa un repositorio temporal y no cambia esta rama ni el repositorio local.
