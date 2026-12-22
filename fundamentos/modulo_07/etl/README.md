# 07 y 08 · Docker para datos y proyecto ETL

Práctica propia basada en [Docker para datos](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/docker-para-datos) y el [proyecto de entorno completo](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/proyecto-entorno-completo) de BigDataStack. Datos ficticios. No marca avance en el sitio.

## 07 · Levantar PostgreSQL

Desde la raíz de la rama de estudios, en PowerShell:

```powershell
Set-Location fundamentos/modulo_07/etl
Copy-Item .env.example .env   # una sola vez, si .env no existe
docker compose config --quiet
docker compose up -d --wait postgres
docker compose exec postgres psql -U datos -d practica -c "SELECT COUNT(id_pedido) FROM pedidos;"
```

En un volumen nuevo, el resultado es 0: `init.sql` crea la tabla. El ETL se conecta a `postgres:5432` dentro de la red de Compose; no se publica el puerto de PostgreSQL. El CSV se monta en solo lectura.

## 08 · CSV → Python → PostgreSQL

```powershell
docker compose run --rm --build etl
docker compose run --rm etl
docker compose exec postgres psql -U datos -d practica -c "SELECT COUNT(id_pedido) AS pedidos, SUM(centavos) AS total_centavos FROM pedidos;"
```

| Con el volumen inicialmente vacío | Leídas | Insertadas | Repetidas exactas | Rechazadas |
| --- | ---: | ---: | ---: | ---: |
| Primera carga | 8 | 3 | 1 | 4 |
| Mismo CSV, segunda carga | 8 | 0 | 4 | 4 |

Resultado esperado: **3 pedidos y 20.000 centavos**. Un ID repetido con importe o fecha diferente se rechaza y se informa en el JSON sin modificar el pedido guardado. Montos en centavos para no sumar con punto flotante. Si falla una operación de base, la transacción revierte la carga. La decisión de este ejercicio es conservar el primer pedido válido y revisar los conflictos; no es un mecanismo de actualización de pedidos.

Para explorar en **pgAdmin**, corré `docker compose --profile ui up -d pgadmin` y abrí `http://localhost:5050`. Entrá con `alumno@example.com` y la contraseña de pgAdmin de tu `.env`. Registrá un servidor con host `postgres`, puerto `5432`, base `practica`, usuario `datos` y la contraseña local de PostgreSQL de tu `.env`. Si no necesitás interfaz, los comandos de `psql` alcanzan. `docker compose --profile ui down` detiene el entorno sin borrar el volumen. No uses `down --volumes` salvo que quieras eliminar los datos de esta práctica.

## Probar sin Docker

```powershell
python etl_pedidos.py --sqlite practica.sqlite
python -m unittest -v
```

El [cuaderno](etl_pedidos.ipynb) ejecuta el mismo ejemplo en SQLite en memoria, sin dependencias externas. Colab no levanta los contenedores. Requiere SQLite 3.35 o superior para `RETURNING`.

**Antes de ejecutar:** ¿qué debería pasar si vuelve a llegar `P001` por 115,00? ¿Y si llega otra vez por 100,50?
