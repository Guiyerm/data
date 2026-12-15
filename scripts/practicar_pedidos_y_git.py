"""Práctica de pedidos y Git, equivalente al notebook 02_pedidos_y_git.ipynb.

Los datos son ficticios. Git se ejecuta en una carpeta temporal.
Probá agregar P002,2500 al ejemplo de importes y actualizar su comprobación.
"""


def main():
    # 1. Leer el CSV con DictReader
    import csv
    from io import StringIO

    csv_pedidos = "id_pedido,fecha,importe\nP001,2026-01-05,1500.00\nP002,2026-01-05,2400.00\nP002,2026-01-05,2400.00\n"

    def leer_pedidos(texto):
        return list(csv.DictReader(StringIO(texto)))

    pedidos = leer_pedidos(csv_pedidos)
    primer_pedido = pedidos[0]
    print(primer_pedido)
    print(primer_pedido["id_pedido"])
    assert primer_pedido["id_pedido"] == "P001"
    assert isinstance(primer_pedido["importe"], str)

    # 2. Detectar códigos repetidos con un conjunto
    def buscar_repetidos(filas):
        vistos = set()
        repetidos = []
        for numero, pedido in enumerate(filas, start=1):
            codigo = pedido["id_pedido"]
            if codigo in vistos:
                repetidos.append((numero, codigo))
            else:
                vistos.add(codigo)
        return repetidos

    repetidos = buscar_repetidos(pedidos)
    for numero, codigo in repetidos:
        print(f"Duplicado en registro {numero}: {codigo}")

    assert repetidos == [(3, "P002")]

    # 3. Comparar con el primer importe
    from decimal import Decimal

    def revisar_importes(filas):
        primeros_importes = {}
        hallazgos = []
        for numero, pedido in enumerate(filas, start=1):
            codigo = pedido["id_pedido"]
            importe = Decimal(pedido["importe"])
            if codigo not in primeros_importes:
                primeros_importes[codigo] = importe
                continue
            primer_importe = primeros_importes[codigo]
            estado = "mismo importe" if importe == primer_importe else "conflicto de importe"
            hallazgos.append((numero, codigo, estado, primer_importe, importe))
        return hallazgos

    csv_conflictos = "id_pedido,importe\nP001,1000\nP002,2000\nP001,1500\nP001,1000.00\n"
    hallazgos = revisar_importes(leer_pedidos(csv_conflictos))
    for numero, codigo, estado, primero, actual in hallazgos:
        print(f"Registro {numero}: {codigo}, {estado} ({primero} vs. {actual})")

    assert [(fila, codigo, estado) for fila, codigo, estado, _, _ in hallazgos] == [
        (3, "P001", "conflicto de importe"),
        (4, "P001", "mismo importe"),
    ]

    # 4. Revisar Git en un repositorio temporal
    from pathlib import Path
    from subprocess import run
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as carpeta:
        def git(*args):
            return run(["git", *args], cwd=carpeta, check=True, capture_output=True, text=True).stdout

        guia = Path(carpeta) / "guia.md"
        git("init", "-q")
        guia.write_text("# Guía\n", encoding="utf-8")
        git("add", "guia.md")
        git("-c", "user.name=Practica local", "-c", "user.email=practica@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "Crear guía")

        guia.write_text("# Guía\nRevisar pedidos repetidos.\n", encoding="utf-8")
        git("add", "guia.md")
        guia.write_text("# Guía\nRevisar pedidos repetidos.\nConservar las dos filas.\n", encoding="utf-8")

        preparado = git("diff", "--staged", "--", "guia.md")
        pendiente = git("diff", "--", "guia.md")
        print(git("status", "--short"), end="")
        print("Preparado (git diff --staged):\n" + preparado)
        print("Sin preparar (git diff):\n" + pendiente)

        assert "+Revisar pedidos repetidos." in preparado
        assert "+Conservar las dos filas." in pendiente


if __name__ == "__main__":
    main()
