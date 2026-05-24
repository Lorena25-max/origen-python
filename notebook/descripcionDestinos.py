import pandas as pd


def describir_datos_destino(
        data_frame_destino_limpio
):

    print("*** DESCRIPCION DATASET DESTINOS ***")

    print(
        f"Numero filas: "
        f"{data_frame_destino_limpio.shape[0]}"
    )

    print(
        f"Numero columnas: "
        f"{data_frame_destino_limpio.shape[1]}"
    )

    print(
        f"Columnas: "
        f"{list(data_frame_destino_limpio.columns)}"
    )

    print("*** TIPOS DE DATOS ***")

    print(data_frame_destino_limpio.dtypes)

    print("*** ESTADISTICAS ***")

    print(
        data_frame_destino_limpio[
            ["precio"]
        ].describe()
    )

    print("*** CONTEOS ***")

    print(
        data_frame_destino_limpio["activo"]
        .value_counts()
    )

    print(
        data_frame_destino_limpio["ciudad"]
        .value_counts()
    )