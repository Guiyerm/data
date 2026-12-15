"""Oficio y ciclo del dato. Implementación propia de una práctica de BigDataStack."""

def rol_de_la_tarea(clase):
    if clase in {"medir", "comparar_periodos"}:
        return "Análisis de datos"
    if clase in {"automatizar_carga", "investigar_duplicados"}:
        return "Ingeniería de datos"
    if clase == "estimar_probabilidad":
        return "Ciencia de datos"
    raise ValueError("Tarea sin clasificar")


def demostrar_practica():
    casos = ["medir", "automatizar_carga", "estimar_probabilidad",
             "comparar_periodos", "investigar_duplicados"]
    esperados = ["Análisis de datos", "Ingeniería de datos", "Ciencia de datos",
                 "Análisis de datos", "Ingeniería de datos"]
    assert [rol_de_la_tarea(caso) for caso in casos] == esperados
    for caso in casos:
        print(caso, "→", rol_de_la_tarea(caso))


if __name__ == "__main__":
    demostrar_practica()
