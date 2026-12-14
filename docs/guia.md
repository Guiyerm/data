# Mini proyecto: pedidos de una tienda

Práctica propia para BigDataStack. Todos los datos son ficticios.

- `datos/pedidos.csv`: entrada de ejemplo. Se espera una fila por pedido.
- `scripts/validar_pedidos.py`: detecta códigos repetidos sin cambiar el archivo.
- [Lógica y ejemplos](logica-duplicados.md): pseudocódigo de la práctica.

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
