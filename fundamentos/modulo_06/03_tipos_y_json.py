"""Ejercicios del módulo 06: Tipos de datos y campos opcionales. Datos ficticios."""

def aplanar_pelicula(pelicula):
    director = pelicula.get("director") or {}
    generos = pelicula.get("generos") or []
    return {"titulo": pelicula["titulo"], "anio": pelicula["anio"],
            "director_nombre": director.get("nombre"), "director_apellido": director.get("apellido"),
            "genero_principal": generos[0] if generos else None}


def resumir_eventos(eventos):
    presentes = sum("importe" in evento for evento in eventos)
    total = sum(e.get("importe", 0) for e in eventos
                if e["tipo"] == "compra" and e.get("importe") is not None)
    return presentes, len(eventos) - presentes, total


def problemas(registro, obligatorios):
    estado = {}
    for campo in obligatorios:
        if campo not in registro:
            estado[campo] = "ausente"
        elif registro[campo] is None:
            estado[campo] = "nulo"
        elif isinstance(registro[campo], str) and not registro[campo].strip():
            estado[campo] = "vacío"
    return estado


def main():
    peliculas = [{"titulo": "Matrix", "anio": 1999, "director": {"nombre": "Lana",
                  "apellido": "Wachowski"}, "generos": ["sci-fi"]},
                 {"titulo": "Documental X", "anio": 2023, "director": None, "generos": []}]
    plano = [aplanar_pelicula(p) for p in peliculas]
    assert plano[0]["director_apellido"] == "Wachowski"
    assert plano[1]["genero_principal"] is None and plano[1]["director_nombre"] is None
    eventos = [{"tipo": "compra", "importe": n} for n in (50, 120, 30)]
    eventos += [{"tipo": "devolucion", "importe": 0}] + [
        {"tipo": t} for t in ("login", "logout", "error")]
    assert resumir_eventos(eventos) == (4, 3, 200)
    ok = dict(nombre="A", email="a@example.invalid", edad=0)
    registros = [ok, dict(ok, nombre="B"), {"nombre": "C", "email": "c@example.invalid"},
                 {"email": "d@example.invalid", "edad": 31},
                 dict(ok, edad=None), dict(ok, nombre="")]
    hallazgos = [problemas(r, ["nombre", "email", "edad"]) for r in registros]
    assert hallazgos == [{}, {}, {"edad": "ausente"}, {"nombre": "ausente"},
                        {"edad": "nulo"}, {"nombre": "vacío"}]
    print("Campos opcionales:", resumir_eventos(eventos), "| Calidad:", hallazgos)


if __name__ == "__main__":
    main()
