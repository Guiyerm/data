"""Módulo 11: laboratorio reproducible de calidad de datos (Python 3.10+)."""
# %% 01 · Dimensiones de calidad y datos ficticios
from collections import Counter
from datetime import date, datetime, timezone
from hashlib import sha256
import hmac
import json
import re
import secrets
import sqlite3

CORTE = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)
FECHA = "2026-12-24"
CONTRATO = {
    "id_pedido": str, "fecha": str, "importe_centavos": int,
    "moneda": str, "estado": str, "email_cliente": str,
}

def pedido(id_pedido, importe, **cambios):
    row = dict(id_pedido=id_pedido, fecha=FECHA, importe_centavos=importe,
               moneda="ARS", estado="PAGADO", email_cliente="cliente@example.invalid")
    row.update(cambios)
    return row

def lote_limpio():
    return [pedido("P101", 12000), pedido("P102", 8500), pedido("P103", 17500)]

def lote_sucio():
    return lote_limpio() + [
        pedido("P104", -100), pedido("P105", 2000, moneda="XXX"),
        pedido("P106", 3000, estado=None),
        pedido("P107", 4000), pedido("P107", 4100),
        pedido("P108", "5000"), pedido("P109", 7000, fecha="2026-12-25"),
    ]

# %% 02 · Contrato: estructura y tipos
def validar_contrato(fila):
    errores = []
    if not isinstance(fila, dict):
        return ["estructura_no_objeto"]
    faltan = CONTRATO.keys() - fila.keys()
    sobran = fila.keys() - CONTRATO.keys()
    if faltan:
        errores.append("faltan_campos")
    if sobran:
        errores.append("campos_inesperados")
    for campo, tipo in CONTRATO.items():
        if campo not in fila:
            continue
        valor = fila[campo]
        if valor is None or (isinstance(valor, str) and not valor.strip()):
            errores.append("nulo_o_vacio:" + campo)
        elif type(valor) is not tipo:
            # bool es subclase de int: no usar isinstance(valor, int).
            errores.append("tipo_invalido:" + campo)
    return errores

# %% 03 · Validez de dominio, formatos y rangos
def validar_reglas(fila, fecha_lote=FECHA):
    if errores := validar_contrato(fila):
        return errores
    errores = []
    if not re.fullmatch(r"P[0-9]{3}", fila["id_pedido"]):
        errores.append("id_invalido")
    if not 0 < fila["importe_centavos"] <= 100_000_000:
        errores.append("importe_fuera_rango")
    if fila["moneda"] not in {"ARS", "USD"}:
        errores.append("moneda_invalida")
    if fila["estado"] not in {"PAGADO", "PENDIENTE", "CANCELADO"}:
        errores.append("estado_invalido")
    try:
        f = date.fromisoformat(fila["fecha"])
        if f.isoformat() != fila["fecha"]:
            errores.append("fecha_formato")
        if fila["fecha"] != fecha_lote:
            errores.append("fecha_fuera_lote")
    except ValueError:
        errores.append("fecha_invalida")
    # El correo no se valida enviando mensajes: solo formato mínimo.
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", fila["email_cliente"]):
        errores.append("email_formato")
    return errores

# %% 04 · Unicidad y cuarentena
def separar_lote(filas, fecha_lote=FECHA):
    claves = Counter(
        fila["id_pedido"] for fila in filas
        if isinstance(fila, dict) and isinstance(fila.get("id_pedido"), str)
        and fila["id_pedido"].strip()
    )
    validas, cuarentena = [], []
    for posicion, fila in enumerate(filas, start=1):
        errores = validar_reglas(fila, fecha_lote)
        clave = fila.get("id_pedido") if isinstance(fila, dict) else None
        if isinstance(clave, str) and claves[clave] > 1:
            errores.append("clave_duplicada")
        if errores:
            # Solo posición y motivos: datos crudos quedan en zona restringida.
            cuarentena.append({"fila": posicion, "motivos": errores})
        else:
            validas.append(fila.copy())
    return validas, cuarentena

def perfil_calidad(filas):
    validas, cuarentena = separar_lote(filas)
    return {"recibidas": len(filas), "validas": len(validas),
            "rechazadas": len(cuarentena),
            "tasa_validas_pct": round(100 * len(validas)/len(filas), 2) if filas else None,
            "motivos": dict(Counter(m for x in cuarentena for m in x["motivos"]))}

# %% 05 · Conciliación de dos orígenes por clave y moneda
def conciliar(origen, destino):
    def indexar(filas):
        indice = {}
        for fila in filas:
            clave = fila["id_pedido"]
            if clave in indice:
                raise ValueError("Conciliación ambigua: clave repetida")
            indice[clave] = (fila["moneda"], fila["importe_centavos"])
        return indice

    o, d = indexar(origen), indexar(destino)
    comunes = o.keys() & d.keys()
    return {
        "faltantes_destino": sorted(o.keys() - d.keys()),
        "solo_destino": sorted(d.keys() - o.keys()),
        "diferentes": sorted(k for k in comunes if o[k] != d[k]),
        "coincidentes": sum(o[k] == d[k] for k in comunes)
    }

# %% 06 · Pruebas de frescura y cobertura
def fresca(captura, corte, max_horas=24):
    if captura.utcoffset() is None or corte.utcoffset() is None:
        raise ValueError("Timestamps sin zona horaria")
    edad = (corte - captura).total_seconds() / 3600
    return 0 <= edad <= max_horas

def validar_manifiesto(filas, esperado):
    # Totales separados por moneda, nunca sumar USD y ARS como si fueran iguales.
    totales = Counter()
    for fila in filas:
        totales[fila["moneda"]] += fila["importe_centavos"]
    return (len(filas) == esperado["cantidad"]
            and dict(totales) == esperado["totales"]
            and sorted(f["id_pedido"] for f in filas) == sorted(esperado["ids"]))

# %% 07 · Protección de datos personales
def minimizar(fila, secreto):
    if not isinstance(secreto, bytes) or len(secreto) < 32:
        raise ValueError("Secreto HMAC de al menos 32 bytes")
    # Pseudonimización: un HMAC no convierte los datos en anónimos.
    token = hmac.new(secreto, fila["email_cliente"].strip().lower().encode(),
                     sha256).hexdigest()
    return {k: v for k, v in fila.items() if k != "email_cliente"} | {"cliente_token": token}

# %% 08 · Quality gate y alertas seguras
def puerta_calidad(filas, manifiesto, corte=CORTE, fecha_lote=FECHA):
    buenas, cuarentena = separar_lote(filas, fecha_lote)
    motivos = []
    if not filas:
        motivos.append("lote_vacio")
    if cuarentena:
        motivos.append("reglas_incumplidas")
    if not fresca(manifiesto["captura"], corte):
        motivos.append("datos_fuera_ventana")
    if not validar_manifiesto(buenas, manifiesto):
        motivos.append("manifiesto_no_conciliado")
    return buenas, cuarentena, motivos

def alerta(lote, cantidad, rechazadas, motivos):
    # El identificador de lote no contiene datos personales; no incluir filas crudas.
    return {"lote": lote, "estado": "BLOQUEADO" if motivos else "OK",
            "recibidas": cantidad, "rechazadas": rechazadas, "motivos": motivos}

# %% 09 · Publicación transaccional e idempotencia
COLUMNAS = ("id_pedido", "fecha", "importe_centavos", "moneda", "estado", "cliente_token")

def base_practica():
    con = sqlite3.connect(":memory:")
    con.execute("""
        CREATE TABLE datamart (
            id_pedido TEXT PRIMARY KEY, fecha TEXT NOT NULL,
            importe_centavos INTEGER NOT NULL CHECK(importe_centavos > 0),
            moneda TEXT NOT NULL CHECK(moneda IN ('ARS','USD')),
            estado TEXT NOT NULL, cliente_token TEXT NOT NULL
        )
    """)
    return con

def publicar(con, filas, manifiesto, secreto, lote="L20261224", fecha_lote=FECHA):
    buenas, cuarentena, motivos = puerta_calidad(filas, manifiesto, fecha_lote=fecha_lote)
    reporte = alerta(lote, len(filas), len(cuarentena), motivos)
    if motivos:
        return reporte | {"cambios": 0}
    minimizadas = [minimizar(fila, secreto) for fila in buenas]
    candidatas = sorted(tuple(fila[c] for c in COLUMNAS) for fila in minimizadas)
    actuales = con.execute(
        "SELECT " + ", ".join(COLUMNAS) + " FROM datamart WHERE fecha=? ORDER BY id_pedido",
        (fecha_lote,)
    ).fetchall()
    if candidatas == actuales:
        return reporte | {"cambios": 0}
    try:
        with con:
            con.execute("DELETE FROM datamart WHERE fecha=?", (fecha_lote,))
            con.executemany("INSERT INTO datamart VALUES (?,?,?,?,?,?)", candidatas)
    except sqlite3.IntegrityError:
        # with revierte la transacción: no se publica una partición incompleta.
        return alerta(lote, len(filas), len(cuarentena), ["error_integridad_destino"]) | {"cambios": 0}
    return reporte | {"cambios": len(candidatas)}

# %% 10 · Proyecto integrador: controles automáticos y publicación
def demo():
    limpio, sucio = lote_limpio(), lote_sucio()
    manifiesto = {"cantidad": 3, "totales": {"ARS": 38000}, "captura": CORTE,
                  "ids": ["P101", "P102", "P103"]}
    secreto = secrets.token_bytes(32)  # solo memoria; en producción usar gestor de secretos
    print("Perfil limpio:", perfil_calidad(limpio))
    print("Perfil sucio:", perfil_calidad(sucio))
    alterado = [limpio[0], pedido("P102", 9000), pedido("P999", 100)]
    print("Conciliación:", conciliar(limpio, alterado))
    con = base_practica()
    try:
        print("Publicación:", json.dumps(publicar(con, limpio, manifiesto, secreto)))
        print("Reproceso:", json.dumps(publicar(con, limpio, manifiesto, secreto)))
        print("Lote defectuoso:", json.dumps(publicar(con, sucio, manifiesto, secreto)))
        print("Filas e importe conservados:", con.execute(
            "SELECT COUNT(*), SUM(importe_centavos) FROM datamart"
        ).fetchone())
    finally:
        con.close()

if __name__ == "__main__":
    demo()
