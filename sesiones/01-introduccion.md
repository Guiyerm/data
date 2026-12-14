# Sesión 1: Ingeniería de datos y análisis

Práctica propia de la [ruta de Ingeniería de Datos de BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/introduccion-ingenieria/que-hace-ingeniero-datos). El caso es ficticio.

## Caso

El archivo diario de ventas llega a tiempo, pero hay pedidos que parecen repetidos. El equipo comercial necesita un total de pedidos confiable.

## Resolución

- **Ingeniería de datos:** antes de publicar, confirmo qué representa cada fila. Si la tabla debe tener una sola fila por pedido, reviso los `id_pedido` repetidos y corrijo los duplicados según una regla validada. Si un pedido tiene varias líneas de productos, esas filas no son duplicados por tener el mismo `id_pedido`. Vuelvo a comprobar el conteo y el importe total antes de publicar la carga.
- **Análisis de datos:** uso la carga validada para calcular cuántos pedidos hubo y mostrar el resultado en el informe comercial.

**Idea clave:** ingeniería deja los datos listos y confiables; análisis los usa para responder una pregunta de negocio.
