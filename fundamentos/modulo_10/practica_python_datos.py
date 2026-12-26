"""Laboratorio propio: pipeline de pedidos de turismo. Datos ficticios, sin red real."""
import argparse
import hashlib
import json
import logging
import tempfile
from pathlib import Path
from time import sleep

import pandas as pd
import requests

LOG = logging.getLogger("modulo10")
CHECKS = 0


def comprobar(condicion, detalle):
    global CHECKS
    if not condicion:
        raise AssertionError(detalle)
    CHECKS += 1
    print(f"OK {CHECKS:02d}: {detalle}")


# 01. Pandas: conservar identificadores y tipar cantidades.
CSV = """pedido_id,moneda,importe_centavos
0001,USD,10000
0002,USD,20000
0003,ARS,150000
0004,ARS,
"""


def pandas_demo(base):
    archivo = base / "pedidos.csv"
    archivo.write_text(CSV, encoding="utf-8")
    tipos = {"pedido_id": "string", "moneda": "string", "importe_centavos": "Int64"}
    df = pd.read_csv(archivo, dtype=tipos)
    comprobar(df.iloc[0]["pedido_id"] == "0001", "El ID conserva sus ceros iniciales")
    comprobar(df["importe_centavos"].isna().sum() == 1, "Un importe ausente no se transforma en cero")
    totales = df.groupby("moneda")["importe_centavos"].sum(min_count=1).to_dict()
    comprobar(totales == {"ARS": 150000, "USD": 30000}, "Se agregan importes por moneda, no entre monedas")
    acumulado = {}
    for chunk in pd.read_csv(archivo, dtype=tipos, chunksize=2):
        for moneda, suma in chunk.groupby("moneda")["importe_centavos"].sum(min_count=1).dropna().items():
            acumulado[moneda] = acumulado.get(moneda, 0) + int(suma)
    comprobar(acumulado == totales, "Lectura en lotes concilia con lectura completa")


# 02. API: GET, timeout, reintentos acotados, paginación.
PAGINAS = {
    1: {"items": [
        {"id": "P001", "estado": "confirmado", "fecha": "2026-12-25", "moneda": "USD", "importe_centavos": 10000},
        {"id": "P002", "estado": "confirmado", "fecha": "2026-12-25", "moneda": "USD", "importe_centavos": 20000},
        {"id": "P003", "estado": "confirmado", "fecha": "2026-12-25", "moneda": "ARS", "importe_centavos": 150000},
    ], "siguiente": 2},
    2: {"items": [
        {"id": "P002", "estado": "confirmado", "fecha": "2026-12-25", "moneda": "USD", "importe_centavos": 20000},
        {"id": "", "estado": "confirmado", "fecha": "2026-12-25", "moneda": "USD", "importe_centavos": 100},
        {"id": "P004", "estado": "confirmado", "fecha": "2026-12-25", "moneda": "USD", "importe_centavos": -100},
        {"id": "P005", "estado": "pendiente", "fecha": "2026-12-25", "moneda": "ARS", "importe_centavos": 5000},
    ], "siguiente": None},
}


class RespuestaSimulada:
    def __init__(self, status, body=None):
        self.status_code = status
        self.headers = {"Retry-After": "1"} if status == 429 else {}
        self._body = body

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code))

    def json(self):
        return self._body


class APISimulada:
    def __init__(self):
        self.llamadas = []

    def get(self, url, params, timeout):
        assert timeout > 0
        pagina = params["page"]
        self.llamadas.append(pagina)
        if len(self.llamadas) == 1:
            return RespuestaSimulada(429)
        return RespuestaSimulada(200, PAGINAS[pagina])


def obtener_json(cliente, url, pagina, intentos=3, esperar=sleep):
    """Solo GET idempotente; reintenta timeout y códigos transitorios."""
    if intentos < 1:
        raise ValueError("intentos debe ser positivo")
    for n in range(intentos):
        try:
            respuesta = cliente.get(url, params={"page": pagina}, timeout=15)
        except (requests.Timeout, requests.ConnectionError):
            if n == intentos - 1:
                raise
            esperar(2 ** n)
            continue
        if respuesta.status_code in (429, 500, 502, 503, 504) and n < intentos - 1:
            # En este laboratorio Retry-After se admite en segundos; no se ignora una espera larga.
            valor = respuesta.headers.get("Retry-After")
            demora = int(valor) if valor and valor.isdecimal() else 2 ** n
            if demora > 60:
                raise RuntimeError("Retry-After excede la espera del lote")
            LOG.warning("reintento pagina=%s HTTP=%s", pagina, respuesta.status_code)
            esperar(demora)
            continue
        respuesta.raise_for_status()
        return respuesta.json()
    raise RuntimeError("No se obtuvo respuesta")


def extraer(cliente, url, esperar=sleep):
    pagina, vistas, datos = 1, set(), []
    while pagina is not None:
        if pagina in vistas or len(vistas) >= 100:
            raise ValueError("Paginacion ciclica o limite superado")
        vistas.add(pagina)
        body = obtener_json(cliente, url, pagina, esperar=esperar)
        if not isinstance(body, dict) or not isinstance(body.get("items"), list):
            raise ValueError("Respuesta sin items")
        datos.extend(body["items"])
        pagina = body["siguiente"]
    return datos


# 03. PRELANDING: conservar respuesta original y calcular huella.
def archivar_raw(base, registros):
    contenido = json.dumps(registros, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    sha = hashlib.sha256(contenido).hexdigest()
    carpeta = base / "prelanding"
    carpeta.mkdir(exist_ok=True)
    destino = carpeta / f"{sha}.json"
    if not destino.exists():
        destino.write_bytes(contenido)
    elif hashlib.sha256(destino.read_bytes()).hexdigest() != sha:
        raise IOError("Huella de original almacenado incorrecta")
    return destino, sha


# 04. CUR: tipos, calidad, filas observables.
def normalizar(registros):
    df = pd.json_normalize(registros)
    columnas = ["id", "estado", "fecha", "moneda", "importe_centavos"]
    if not set(columnas).issubset(df.columns):
        raise ValueError("Faltan columnas")
    df = df[columnas].copy()
    df["id"] = df["id"].astype("string").str.strip()
    df["fecha"] = pd.to_datetime(df["fecha"], format="%Y-%m-%d", errors="coerce").dt.normalize()
    importe = pd.to_numeric(df["importe_centavos"], errors="coerce")
    enteros_no_negativos = importe.notna() & importe.ge(0) & importe.mod(1).eq(0)
    df["importe_centavos"] = importe.where(enteros_no_negativos).astype("Int64")
    valido = (df["id"].notna() & df["id"].ne("") & df["fecha"].notna()
              & df["moneda"].isin(["ARS", "USD"]) & df["estado"].isin(["confirmado", "pendiente"])
              & df["importe_centavos"].notna()).fillna(False)
    return df.loc[valido].copy(), df.loc[~valido].copy()


# 05. REF: duplicados exactos, conflictos y datos del lote.
def identificar(vigentes):
    # Primero se distingue una copia exacta de dos contenidos distintos para la misma clave.
    unicos = vigentes.drop_duplicates().copy()
    duplicados = len(vigentes) - len(unicos)
    conflictos = unicos["id"].duplicated(keep=False)
    if conflictos.any():
        raise ValueError("Dos contenidos diferentes para una misma clave: revisar antes de publicar")
    return unicos, duplicados


def metricas(df):
    confirmados = df.loc[df["estado"].eq("confirmado")]
    return confirmados.groupby("moneda").agg(
        pedidos=("id", "nunique"), importe_centavos=("importe_centavos", "sum")
    ).reset_index().sort_values("moneda").reset_index(drop=True)


# 06. LOAD: ejemplo acotado de foto completa, Parquet y publicación por reemplazo local.
def publicar(df, ruta):
    """El archivo vigente solo se reemplaza después de verificar el nuevo."""
    propuesto = df.sort_values("id").reset_index(drop=True)
    if ruta.exists():
        anterior = pd.read_parquet(ruta).sort_values("id").reset_index(drop=True)
        if anterior.equals(propuesto):
            return False
    tmp = ruta.with_suffix(".tmp.parquet")
    propuesto.to_parquet(tmp, index=False, engine="pyarrow")
    if not pd.read_parquet(tmp).equals(propuesto):
        tmp.unlink(missing_ok=True)
        raise IOError("La recarga de Parquet difiere del lote")
    tmp.replace(ruta)
    return True


# 07. ETL: bitácora estructurada y reconciliación de extremo a extremo.
def pipeline(registros, base):
    original, huella = archivar_raw(base, registros)
    cur, rechazados = normalizar(registros)
    ref, duplicados = identificar(cur)
    if len(registros) != len(ref) + len(rechazados) + duplicados:
        raise AssertionError("Lote no conciliado")
    actualizado = publicar(ref, base / "pedidos.parquet")
    resumen = {
        "sha256": huella,
        "raw": len(registros), "rechazados": len(rechazados),
        "duplicados_exactos": duplicados, "ref": len(ref),
        "publicado": actualizado, "estado": "OK",
    }
    with (base / "bitacora.jsonl").open("a", encoding="utf-8") as salida:
        salida.write(json.dumps(resumen, ensure_ascii=False) + "\n")
    LOG.info("lote=%s", json.dumps(resumen))
    return resumen, original, metricas(ref)


def laboratorio(base):
    global CHECKS
    CHECKS = 0
    pandas_demo(base)
    api = APISimulada()
    esperas = []
    registros = extraer(api, "https://api.ejemplo.invalid/pedidos", esperar=esperas.append)
    comprobar(api.llamadas == [1, 1, 2] and esperas == [1], "429 respeta Retry-After; 2 páginas, 3 llamadas")
    comprobar(len(registros) == 7, "Se reciben las siete observaciones")
    api_siempre = APISimulada()
    api_siempre.get = lambda *args, **kwargs: RespuestaSimulada(503)
    esperas_fallo = []
    try:
        obtener_json(api_siempre, "https://api.ejemplo.invalid", 1, esperar=esperas_fallo.append)
    except requests.HTTPError:
        comprobar(esperas_fallo == [1, 2], "503 persistente agota tres intentos, sin bucle infinito")
    else:
        raise AssertionError("Se esperaba HTTPError")
    primero, raw, dm = pipeline(registros, base)
    comprobar(hashlib.sha256(raw.read_bytes()).hexdigest() == primero["sha256"], "Huella de RAW verificada")
    comprobar(len(json.loads(raw.read_text(encoding="utf-8"))) == 7, "El original conserva inválidos y duplicados")
    comprobar(primero["rechazados"] == 2, "ID vacío e importe negativo se rechazan")
    comprobar(primero["duplicados_exactos"] == 1 and primero["ref"] == 4, "Se elimina una copia exacta y quedan cuatro claves")
    comprobar(dm.to_dict("records") == [
        {"moneda": "ARS", "pedidos": 1, "importe_centavos": 150000},
        {"moneda": "USD", "pedidos": 2, "importe_centavos": 30000},
    ], "Datamart cuenta solo confirmados y separa moneda")
    vigente = base / "pedidos.parquet"
    contenido = vigente.read_bytes()
    segundo, _, _ = pipeline(registros, base)
    comprobar(primero["publicado"] and not segundo["publicado"], "Reproceso idempotente: no reemplaza Parquet")
    comprobar(vigente.read_bytes() == contenido and len(pd.read_parquet(vigente)) == 4, "Archivo vigente permanece idéntico")
    comprobar(len(list((base / "prelanding").glob("*.json"))) == 1, "Reproceso no duplica RAW")
    conflicto = registros + [dict(registros[0], importe_centavos=99999)]
    try:
        pipeline(conflicto, base)
    except ValueError:
        comprobar(vigente.read_bytes() == contenido, "Conflicto de clave bloquea publicación y preserva snapshot")
    else:
        raise AssertionError("Se esperaba conflicto")
    bitacora = [json.loads(linea) for linea in (base / "bitacora.jsonl").read_text(encoding="utf-8").splitlines()]
    comprobar(len(bitacora) == 2 and [x["publicado"] for x in bitacora] == [True, False],
              "Bitácora registra las dos ejecuciones correctas")
    print("\nData mart:")
    print(dm.to_string(index=False))
    print(f"\n{CHECKS} comprobaciones correctas.")
    return CHECKS


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    with tempfile.TemporaryDirectory() as tmp:
        laboratorio(Path(tmp))


if __name__ == "__main__":
    main()
