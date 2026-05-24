import pandas as pd


def describir_datos_reserva(
        data_frame_reserva_limpio
):

    print("*** DESCRIPCION RESERVAS ***")

    print(
        f"Filas: "
        f"{data_frame_reserva_limpio.shape[0]}"
    )

    print(
        f"Columnas: "
        f"{data_frame_reserva_limpio.shape[1]}"
    )

    print(
        f"{list(data_frame_reserva_limpio.columns)}"
    )

    print("*** TIPOS DATOS ***")

    print(
        data_frame_reserva_limpio.dtypes
    )

    print("*** ESTADISTICAS ***")

    print(
        data_frame_reserva_limpio[
            ["totalpagado", "cantidadpersonas"]
        ].describe()
    )

    print("*** CONTEOS ***")

    print(
        data_frame_reserva_limpio[
            "estado"
        ].value_counts()
    )

    print("*** FECHAS ***")

    print(
        data_frame_reserva_limpio[
            "fechareserva"
        ].min()
    )

    print(
        data_frame_reserva_limpio[
            "fechareserva"
        ].max()
    )