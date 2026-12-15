"""Ejercicios del módulo 06: Parquet: conversión, metadatos y proyección. Datos ficticios."""

import csv
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from time import perf_counter

COLUMNAS_MINIMAS = {
    "facturación por país": ("pais", "importe"),
    "pedidos por método": ("metodo_pago",),
    "ticket por mes": ("fecha", "importe"),
    "ranking de clientes": ("cliente", "importe"),
}


def generar_ventas(ruta, cantidad=50_000):
    rng = Random(123)
    productos = ("Laptop", "Mouse", "Teclado", "Monitor", "Webcam")
    ciudades = ("Madrid", "Barcelona", "Valencia")
    with ruta.open("w", encoding="utf-8", newline="") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["id", "producto", "importe", "ciudad", "fecha"])
        for id_venta in range(1, cantidad + 1):
            producto = rng.choice(productos)
            importe = round(rng.uniform(10, 500), 2)
            ciudad = rng.choice(ciudades)
            fecha = f"2026-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"
            writer.writerow((id_venta, producto, importe, ciudad, fecha))


def comparar_parquet(ruta_csv, ruta_parquet):
    import pandas as pd
    from pyarrow.parquet import ParquetFile

    pd.read_csv(ruta_csv).to_parquet(ruta_parquet, engine="pyarrow", index=False,
                                    compression="snappy", row_group_size=10_000)
    archivo = ParquetFile(ruta_parquet)
    datos_meta = {
        "filas": archivo.metadata.num_rows,
        "columnas": archivo.metadata.num_columns,
        "grupos": archivo.metadata.num_row_groups,
        "tipos": {campo.name: str(campo.type) for campo in archivo.schema_arrow},
    }
    t0 = perf_counter()
    desde_csv = pd.read_csv(ruta_csv)
    total_csv = round(float(desde_csv["importe"].sum()), 2)
    duracion_csv = perf_counter() - t0
    t0 = perf_counter()
    solo_importe = pd.read_parquet(ruta_parquet, columns=["importe"], engine="pyarrow")
    total_parquet = round(float(solo_importe["importe"].sum()), 2)
    duracion_parquet = perf_counter() - t0
    por_producto = pd.read_parquet(ruta_parquet, columns=["producto", "importe"], engine="pyarrow")
    esperado = desde_csv.groupby("producto")["importe"].sum().round(2)
    pd.testing.assert_series_equal(por_producto.groupby("producto")["importe"].sum().round(2), esperado)
    assert list(solo_importe) == ["importe"] and total_csv == total_parquet
    assert list(por_producto) == ["producto", "importe"]
    return (datos_meta, total_csv, esperado.to_dict(),
            (ruta_csv.stat().st_size, ruta_parquet.stat().st_size),
            (duracion_csv, duracion_parquet))


def main():
    assert COLUMNAS_MINIMAS["pedidos por método"] == ("metodo_pago",)
    with TemporaryDirectory() as carpeta:
        csv_path, parquet_path = Path(carpeta) / "ventas.csv", Path(carpeta) / "ventas.parquet"
        generar_ventas(csv_path)
        meta, total, agrupados, tamanos, tiempos = comparar_parquet(csv_path, parquet_path)
        assert (meta["filas"], meta["columnas"], meta["grupos"]) == (50_000, 5, 5)
        assert total == 12_727_244.05 and round(sum(agrupados.values()), 2) == total
        print("Metadatos:", meta)
        print("Bytes CSV / Parquet:", tamanos)
        print("Total idéntico:", total, "| Por producto:", agrupados)
        print("Segundos CSV / Parquet:", tiempos)


if __name__ == "__main__":
    main()
