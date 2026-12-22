# Módulo 07 · Docker y contenedores

**Prácticas propias, lecciones 01–08.** Sigue el orden de [Docker y contenedores en BigDataStack](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker). No reproduce las consignas privadas ni marca avance en la plataforma. Se usa un lote ficticio de pedidos, sin datos de clientes.

| Lección | Práctica | Código |
| --- | --- | --- |
| [01 · Qué es Docker](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/que-es-docker) | Fijar el resultado esperado de un control que debe dar lo mismo en distintos entornos. | [Python](conciliar_en_docker.py) · [Cuaderno](conciliar_en_docker.ipynb) |
| [02 · Instalación](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/instalar-docker-desktop) | Verificar que el cliente encuentre el motor y que un contenedor llegue a ejecutarse. | [Comandos](#02--comprobar-docker) |
| [03 · Primer contenedor](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/tu-primer-contenedor) | Ejecutar el mismo control con Python en una imagen y montar el lote en solo lectura. | [Comandos](#03--ejecutar-con-una-imagen-existente) |
| [04 · Imágenes y Dockerfiles](https://bigdatastack.dev/profesion/ingenieria-datos/entrenamiento/docker/imagenes-y-dockerfiles) | Construir una imagen que empaquete el código, con los CSV separados. | [Dockerfile](Dockerfile) · [Comandos](#04--construir-una-imagen-propia) |
| [05 · Docker Compose](compose/README.md#05--esperar-a-postgresql-y-comprobar-la-conexión) | Esperar a PostgreSQL y validar la conexión desde el contenedor Python. | [Compose](compose/compose.yaml) |
| [06 · Redes y volúmenes](compose/README.md#06--conservar-la-auditoría-al-recrear-postgresql) | Repetir un lote sin duplicarlo y comprobar que la auditoría sobrevive a recrear la base. | [Python](compose/auditar_lotes.py) · [Cuaderno](compose/auditar_lotes.ipynb) |
| [07 · Docker para datos](etl/README.md#07--levantar-postgresql) | Levantar PostgreSQL, inicializar la tabla y comprobar el servicio. | [Compose](etl/compose.yaml) |
| [08 · Proyecto ETL](etl/README.md#08--csv--python--postgresql) | Cargar pedidos, separar rechazos y verificar que una reejecución no duplique registros. | [Python](etl/etl_pedidos.py) · [Cuaderno](etl/etl_pedidos.ipynb) |

## 01 · Fijar la referencia

Desde la raíz del repo en **PowerShell**, en la rama `estudio/sesion-02`:

```powershell
Set-Location fundamentos/modulo_07
python conciliar_en_docker.py datos/origen.csv datos/destino.csv
```

La salida real tiene **4 filas de cada lado**, pero faltan `P003` y `P004`, y sobra una ocurrencia de `P002` y una de `P005`. La conciliación devuelve `false`. El control compara ocurrencias por ID, no solo el conteo de filas ni una lista de IDs distintos. Si se comparan dos archivos iguales sin IDs vacíos, da `true`.

## 02 · Comprobar Docker

```powershell
docker version
docker run --rm hello-world
```

`docker version` debería mostrar **Client** y **Server**. Si solo muestra el cliente y un error de conexión, abrí Docker Desktop y esperá a que arranque su motor; todavía no es un problema del script.

## 03 · Ejecutar con una imagen existente

Desde `fundamentos/modulo_07`:

```powershell
$practica = $PWD.Path
docker run --rm --mount "type=bind,source=$practica,target=/practica,readonly" python:3.12-slim python /practica/conciliar_en_docker.py /practica/datos/origen.csv /practica/datos/destino.csv
```

- `python:3.12-slim` elige la imagen; lo que sigue es el comando dentro del contenedor.
- `readonly` protege la carpeta de entrada; `--rm` limpia el contenedor, no los archivos de la PC.
- El JSON esperado es el mismo que en Python local. El .ipynb no intenta ejecutar Docker en Colab.

## 04 · Construir una imagen propia

```powershell
$datos = (Resolve-Path datos).Path
docker build -t pedidos-control:07 .
docker run --rm --mount "type=bind,source=$datos,target=/datos,readonly" pedidos-control:07
```

El archivo `.dockerignore` deja fuera los CSV de la construcción. Podés ejecutar la misma imagen con otro lote sin reconstruirla. El proceso corre como usuario no privilegiado.

**Prueba útil para un pipeline:** agregar `--estricto` al final junto a las rutas explícitas. Devuelve 1 si la conciliación no cierra, 0 si cierra y 2 ante un error de lectura o de formato.

```powershell
docker run --rm --mount "type=bind,source=$datos,target=/datos,readonly" pedidos-control:07 /datos/origen.csv /datos/destino.csv --estricto
$LASTEXITCODE  # esperado: 1
docker run --rm --mount "type=bind,source=$datos,target=/datos,readonly" pedidos-control:07 /datos/origen.csv /datos/origen.csv --estricto
$LASTEXITCODE  # esperado: 0
```

**Pregunta:** ¿qué cambiarías para ejecutar otro lote sin tocar ni reconstruir la imagen?

**Continuación:** [lecciones 05 y 06, Compose, redes y volúmenes](compose/README.md). [Lecciones 07 y 08: Docker para datos y proyecto CSV → Python → PostgreSQL](etl/README.md).
