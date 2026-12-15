"""Terminal, rutas y archivos. Implementación propia de una práctica de BigDataStack."""

import csv
from pathlib import Path
from shutil import copyfile, rmtree
from tempfile import TemporaryDirectory


def tareas_del_cron(texto):
    tareas = {}
    for linea in texto.splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        minuto, hora, dia, mes, semana, comando = linea.split(maxsplit=5)
        tareas[comando] = (f"{int(hora):02}:{int(minuto):02}", semana)
    return tareas


def ordenar_archivos(raiz):
    for nombre in ("datos", "scripts", "docs", "backup", "cache", "exportacion"):
        (raiz / nombre).mkdir()
    csv_inicial = raiz / "ventas-enero.csv"
    csv_inicial.write_text("id_pedido,importe\nP01,1200\nP02,3400\n", encoding="utf-8")
    copia = raiz / "backup" / "ventas-enero-backup.csv"
    copyfile(csv_inicial, copia)
    destino = csv_inicial.rename(raiz / "datos" / "ventas-enero.csv")

    for nombre in ("temp1.txt", "temp2.txt"):
        ruta = raiz / nombre
        ruta.touch()
        ruta.unlink()
    rmtree(raiz / "cache")

    assert destino.read_bytes() == copia.read_bytes()
    assert not (raiz / "cache").exists()
    exportado = raiz / "exportacion" / "pedidos.csv"
    copyfile(destino, exportado)
    with exportado.open(encoding="utf-8", newline="") as archivo:
        filas = sum(1 for _ in csv.DictReader(archivo))
    (raiz / "filas.txt").write_text(str(filas) + "\n", encoding="utf-8")
    return filas


def demostrar_practica():
    with TemporaryDirectory() as directorio:
        raiz = Path(directorio)
        assert ordenar_archivos(raiz) == 2
        assert (raiz / "filas.txt").read_text(encoding="utf-8").strip() == "2"
    cron = "15 02 * * * cargar_pedidos\n30 08 * * 1 informe_semanal"
    tareas = tareas_del_cron(cron)
    assert tareas == {"cargar_pedidos": ("02:15", "*"), "informe_semanal": ("08:30", "1")}
    print("2 pedidos sin contar el encabezado; respaldo idéntico; temporales retirados.")
    print("Cron ficticio: carga 02:15 y reporte los lunes a las 08:30.")


if __name__ == "__main__":
    demostrar_practica()
