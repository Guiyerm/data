# Pensamiento lógico: detectar pedidos duplicados

Práctica propia para una tienda ficticia. En este archivo debe haber una sola fila por `id_pedido`.

## Regla

Recordar todos los códigos de pedido que ya aparecieron. Si el código de la fila actual ya está entre los guardados, marcar esa fila como duplicada. No borrar nada del archivo de entrada.

## Pseudocódigo

```text
vistos ← conjunto vacío
para cada fila del archivo:
    codigo ← código de pedido de la fila
    si codigo está en vistos:
        marcar la fila como duplicada
    si no:
        guardar codigo en vistos
```

## Ejemplos

| Códigos en orden | Fila marcada |
| --- | --- |
| `P001, P002, P002` | Tercera fila: `P002` |
| `P001, P002, P001` | Tercera fila: `P001` |
| `P001, P002, P003` | Ninguna |

Esta regla no se aplica sin cambios a una tabla que tiene una fila por producto de cada pedido.
