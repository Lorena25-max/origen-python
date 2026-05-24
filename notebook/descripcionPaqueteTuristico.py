import pandas as pd


def describir_datos_paquete(
        data_frame_paquete_limpio
):

    print("*** DESCRIPCION PAQUETES ***")

    print(
        f"Filas: "
        f"{data_frame_paquete_limpio.shape[0]}"
    )

    print(
        f"Columnas: "
        f"{data_frame_paquete_limpio.shape[1]}"
    )

    print(
        f"{list(data_frame_paquete_limpio.columns)}"
    )

    print("*** TIPOS DATOS ***")

    print(
        data_frame_paquete_limpio.dtypes
    )

    print("*** ESTADISTICAS ***")

    print(
        data_frame_paquete_limpio[
            ["precio", "cupos"]
        ].describe()
    )

    print("*** CONTEOS ***")

    print(
        data_frame_paquete_limpio[
            "duracion"
        ].value_counts()
    )

    print(
        data_frame_paquete_limpio[
            "incluye"
        ].value_counts()
    )