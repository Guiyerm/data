"""Lógica: gestor de gastos, quiz y agenda. Implementación propia de una práctica de BigDataStack."""

from collections import defaultdict
from decimal import Decimal, InvalidOperation


def resumen_gastos(gastos):
    categorias = defaultdict(Decimal)
    for gasto in gastos:
        categorias[gasto["categoria"]] += gasto["importe"]
    return (sum(categorias.values(), Decimal(0)), dict(categorias),
            max(gastos, key=lambda g: g["importe"], default=None))


def gestor(leer=input, mostrar=print):
    gastos = []
    while True:
        opcion = leer("1 Añadir | 2 Listar | 3 Resumen | 4 Buscar | 5 Salir: ").strip()
        if opcion == "1":
            concepto = leer("Concepto: ").strip()
            categoria = leer("Categoría: ").strip().casefold()
            try:
                importe = Decimal(leer("Importe: ").strip())
                if not concepto or not categoria or not importe.is_finite() or importe <= 0:
                    raise ValueError
            except (InvalidOperation, ValueError):
                mostrar("Gasto inválido")
                continue
            gastos.append(dict(concepto=concepto, categoria=categoria, importe=importe))
        elif opcion == "2":
            mostrar(gastos)
        elif opcion == "3":
            mostrar(resumen_gastos(gastos))
        elif opcion == "4":
            filtro = leer("Categoría o importe mínimo: ").strip().casefold()
            try:
                minimo = Decimal(filtro)
                encontrados = [g for g in gastos if minimo.is_finite() and g["importe"] >= minimo]
            except InvalidOperation:
                encontrados = [g for g in gastos if g["categoria"] == filtro]
            mostrar(encontrados)
        elif opcion == "5":
            return gastos
        else:
            mostrar("Opción inválida")


PREGUNTAS = [
    ("¿Qué planeta es el más grande?", ["Tierra", "Júpiter", "Marte"], 2),
    ("¿Cuántos minutos hay en una hora?", ["30", "90", "60"], 3),
    ("¿Qué instrumento tiene teclas?", ["Piano", "Flauta", "Tambor"], 1),
    ("¿Cuál es el mayor océano?", ["Atlántico", "Pacífico", "Índico"], 2),
    ("¿Qué número es primo?", ["9", "15", "17"], 3),
]


def quiz(leer=input, mostrar=print):
    aciertos = 0
    for pregunta, opciones, correcta in PREGUNTAS:
        mostrar(pregunta)
        for i, opcion in enumerate(opciones, 1):
            mostrar(f"{i}. {opcion}")
        aciertos += leer("Respuesta: ").strip() == str(correcta)
    return aciertos


def agenda(leer=input, mostrar=print):
    contactos = {}
    while True:
        opcion = leer("1 Añadir | 2 Buscar | 3 Listar | 4 Quitar | 5 Salir: ").strip()
        if opcion == "5":
            return contactos
        if opcion == "3":
            mostrar(list(contactos.values()))
        elif opcion in {"1", "2", "4"}:
            nombre = leer("Nombre: ").strip()
            clave = nombre.casefold()
            if opcion == "1" and clave:
                contactos[clave] = {"nombre": nombre, "telefono": leer("Tel.: "),
                                    "email": leer("Correo: ")}
            elif opcion == "2":
                mostrar([c for k, c in contactos.items() if clave in k])
            elif opcion == "4":
                contactos.pop(clave, None)


def simulador(eventos):
    entradas = iter(eventos)
    return lambda _: next(entradas)


def demostrar_practica():
    gastos_base = [
        {"concepto": "Viaje", "categoria": "transporte", "importe": Decimal("19.00")},
        {"concepto": "Pan", "categoria": "comida", "importe": Decimal("8.50")},
        {"concepto": "Fruta", "categoria": "comida", "importe": Decimal("7.50")},
    ]
    total, categorias, mayor = resumen_gastos(gastos_base)
    assert (total, categorias["comida"], mayor["concepto"]) == (Decimal(35), Decimal(16), "Viaje")
    salidas = []
    gastos = gestor(simulador(["1", "Pan", "Comida", "8.5", "1", "Error", "comida",
                               "NaN", "3", "4", "8", "5"]), salidas.append)
    assert len(gastos) == 1 and salidas[0] == "Gasto inválido" and salidas[-1] == gastos
    assert quiz(simulador(["2", "3", "2", "2", "3"]), lambda _: None) == 4
    respuestas = []
    contactos = agenda(simulador(["1", "Alex", "0000", "alex@example.invalid",
                                  "2", "ale", "3", "4", "Alex", "5"]), respuestas.append)
    assert not contactos and respuestas[0][0]["nombre"] == "Alex"
    print("Pasaron el resumen, el gestor, el quiz y la agenda.")


if __name__ == "__main__":
    demostrar_practica()
