"""Ejercicios del módulo 06: Almacenamiento, tamaños y paralelismo. Datos ficticios."""

from math import ceil


def tamanos():
    return (1_000_000 * 200 / 1024**2,
            365 * 50_000 * 150 / 1024**3,
            10_000_000 * 100 * 300 * 365 / 1024**4)


def comparar_mudanza(cajas, personas, segundos_por_caja):
    max_por_persona = ceil(cajas / personas)
    secuencial = cajas * segundos_por_caja
    paralelo = max_por_persona * segundos_por_caja
    return max_por_persona, secuencial, paralelo, secuencial / paralelo


def main():
    medidas = tuple(round(t, 2) for t in tamanos())
    assert medidas == (190.73, 2.55, 99.59)
    mudanza = comparar_mudanza(1000, 10, 0.001)
    assert mudanza == (100, 1.0, 0.1, 10.0)
    print("MiB, GiB, TiB:", medidas)
    print("Cajas por persona, secuencial, paralelo, mejora:", mudanza)


if __name__ == "__main__":
    main()
