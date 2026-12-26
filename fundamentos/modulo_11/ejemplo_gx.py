"""Práctica opcional de GX Core 1.25.0: requiere entorno aparte con GX y pandas."""
import great_expectations as gx
import pandas as pd

def demo_gx():
    print("Versión instalada:", gx.__version__)
    df = pd.DataFrame({"id_pedido": ["P101", "P102", "P102"],
                       "importe_centavos": [12000, -100, None]})
    contexto = gx.get_context(mode="ephemeral")
    fuente = contexto.data_sources.add_pandas("pedidos_local")
    activo = fuente.add_dataframe_asset(name="lote")
    definicion = activo.add_batch_definition_whole_dataframe("lote_completo")
    lote = definicion.get_batch(batch_parameters={"dataframe": df})
    reglas = [
        ("pk_unica", gx.expectations.ExpectColumnValuesToBeUnique(column="id_pedido")),
        ("importe_presente", gx.expectations.ExpectColumnValuesToNotBeNull(column="importe_centavos")),
        ("importe_valido", gx.expectations.ExpectColumnValuesToBeBetween(
            column="importe_centavos", min_value=1, max_value=100_000_000)),
    ]
    resultados = {nombre: bool(lote.validate(regla).success) for nombre, regla in reglas}
    print(resultados)
    if any(resultados.values()):
        raise AssertionError("El ejemplo defectuoso debe fallar las tres expectativas")
    # Solo métricas en logs; nunca mostrar los valores rechazados si contienen PII.
    return resultados

if __name__ == "__main__":
    demo_gx()
