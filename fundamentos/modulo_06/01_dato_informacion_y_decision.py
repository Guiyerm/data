"""Ejercicios del módulo 06: Dato, información y decisión. Datos ficticios."""

def decidir_temperatura(lecturas, limite=8):
    if not lecturas:
        raise ValueError("Se requiere al menos una lectura")
    fuera = sum(valor > limite for valor in lecturas)
    if lecturas[-1] <= limite:
        return fuera, "normal"
    return fuera, "urgente" if lecturas[-1] > lecturas[0] else "alerta"


def clasificar_email(valor):
    return "nulo" if valor is None else "vacío" if not valor.strip() else "presente"


def main():
    grupos = [[4.2, 4.5, 5.1, 6.8, 7.9, 9.1],
              [9.5, 9.0, 8.8, 8.6, 8.4, 8.2],
              [6.1, 6.8, 7.4, 7.9, 8.5]]
    resultados = [decidir_temperatura(g) for g in grupos]
    assert resultados == [(1, "urgente"), (6, "alerta"), (1, "urgente")]
    assert [clasificar_email(x) for x in (None, "", "demo@example.invalid")] == [
        "nulo", "vacío", "presente"]
    print("Almacenes A, B y C:", resultados)


if __name__ == "__main__":
    main()
