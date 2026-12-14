# El viaje de un pedido

Práctica propia de la [lección 3 de BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/introduccion-ingenieria/ciclo-del-dato). El caso y los datos son ficticios.

## Recorrido

1. **Origen:** la tienda registra la compra en su sistema de ventas.
2. **Ingesta:** se recibe el archivo nocturno de pedidos y se conserva una copia sin modificar.
3. **Limpieza:** se identifica y corrige la duplicación real, sin descartar líneas de productos válidas.
4. **Transformación:** se arma una fila por pedido, con fecha e importe total.
5. **Almacenamiento:** se guarda la tabla lista para consultar, separada del archivo original.
6. **Consumo:** el analista usa la tabla para contar los pedidos del día.

## Práctica: faltan dos pedidos en el informe

Primero comparo los registros de compra del archivo original con la tabla final por `id_pedido`, para ver qué pedidos faltan y no solo si difieren los totales.

- **El pedido está en el archivo, pero no en la tabla final:** reviso si quedó fuera en la ingesta, alguna validación o la transformación.
- **El pedido existe en el sistema de ventas, pero no está en el archivo:** reviso la exportación.
- **El pedido está en la tabla final, pero no aparece en el informe:** reviso los filtros y la actualización del informe.
