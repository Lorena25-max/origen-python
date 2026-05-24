# Toda rutina de análisis debe describir el dataset

# 1. Es importante conocer cuántos registros tengo
# 2. Es importante conocer cuántos atributos tengo
# 3. Es útil tener acceso a una lista con los nombres de los atributos
# 4. Es útil hacer conteos de algunas columnas de interés
# 5. Es útil conocer las estadísticas descriptivas de los campos numéricos

import pandas as pd


def describir_datos_cliente(data_frame_cliente_limpio):

    print("*** DESCRIPCION DEL DATASET CLIENTES ***")

    print(f"Numero de filas del dataset: {data_frame_cliente_limpio.shape[0]}")

    print(f"Numero de columnas del dataset: {data_frame_cliente_limpio.shape[1]}")

    print(f"Lista de columnas disponibles: {list(data_frame_cliente_limpio.columns)}")

    print(f"Tipos de dato de cada atributo: ")

    print(data_frame_cliente_limpio.dtypes)

    # Estadísticas numéricas

    print("*** ESTADISTICAS ***")

    print(
        data_frame_cliente_limpio[
            ["documento", "telcliente"]
        ].describe()
    )

    # Conteos importantes

    print("*** CONTEOS ***")

    print(
        data_frame_cliente_limpio["estado"].value_counts()
    )

    # Descripción de fechas

    print("*** DESCRIPCION DE FECHAS ***")

    print(
        data_frame_cliente_limpio["fecha_registro"].min()
    )

    print(
        data_frame_cliente_limpio["fecha_registro"].max()
    )