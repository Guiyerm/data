# Docker 05–06 · Compose, redes y volúmenes

Dos prácticas propias que siguen el orden de [Docker Compose](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/docker-compose-orquestar) y [Volúmenes y redes](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/volumenes-y-redes). Reutilizan el ejemplo ficticio de pedidos de las lecciones anteriores. Las credenciales del YAML son solo para el laboratorio local; no se publica el puerto de PostgreSQL.

[Ver Python](auditar_lotes.py) · [Ver notebook](auditar_lotes.ipynb) · [Ver Compose](compose.yaml)

## 05 · Esperar a PostgreSQL y comprobar la conexión

Desde la raíz del repositorio en `estudio/sesion-02`, con Docker Desktop iniciado:

```powershell
cd fundamentos/modulo_07/compose
docker compose config --quiet
docker compose up -d --wait db
docker compose run --rm --build auditoria comprobar
```

**Resultado esperado:** `{"conexion": "ok", "resultado": 1}`. El contenedor Python usa `db`, que es el nombre del servicio en la red de Compose. Desde ese contenedor, `localhost` sería el propio contenedor Python. `service_healthy` espera el chequeo inicial de PostgreSQL; `SELECT 1` prueba que la aplicación puede autenticarse y consultar.

**Pregunta:** ¿necesitás publicar el puerto 5432 en tu PC para que estos dos servicios se comuniquen?

## 06 · Conservar la auditoría al recrear PostgreSQL

```powershell
docker compose run --rm auditoria guardar demo-001 4 4 2 2
docker compose run --rm auditoria guardar demo-001 4 4 2 2
docker compose down
docker compose up -d --wait db
docker compose run --rm auditoria listar
```

**Resultado esperado:** en una primera corrida con el volumen vacío, el primer `guardar` devuelve `insertado: true` y el segundo `false`. Al recrear el servicio, `listar` devuelve una fila: `demo-001`, cuatro filas a cada lado, dos faltantes y dos sobrantes. El volumen `auditoria_db` conserva el resultado. Si repetís toda la práctica sin borrar el volumen, ambos `guardar` devuelven `false`.

```powershell
docker compose run --rm auditoria guardar demo-001 4 4 0 0
```

Con el lote anterior guardado, el comando devuelve código 2 porque el ID ya existe con otros valores. No se sobrescribe la auditoría. **No uses `docker compose down -v` si querés conservarla:** elimina el volumen de este laboratorio.

**En Colab:** el notebook ejecuta el mismo control de conexión y la misma lógica SQL de auditoría con SQLite. No arranca contenedores ni valida la red o el volumen de Docker.
