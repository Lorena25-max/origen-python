import pandas as pd


def describir_datos_pago(
        data_frame_pago_limpio
):

    print("*** DESCRIPCION PAGOS ***")

    print(
        f"Filas: "
        f"{data_frame_pago_limpio.shape[0]}"
    )

    print(
        f"Columnas: "
        f"{data_frame_pago_limpio.shape[1]}"
    )

    print(
        f"{list(data_frame_pago_limpio.columns)}"
    )

    print("*** TIPOS DATOS ***")

    print(
        data_frame_pago_limpio.dtypes
    )

    print("*** ESTADISTICAS ***")

    print(
        data_frame_pago_limpio[
            ["totalpagado"]
        ].describe()
    )

    print("*** CONTEOS ***")

    print(
        data_frame_pago_limpio[
            "metodopago"
        ].value_counts()
    )

    print(
        data_frame_pago_limpio[
            "estadopago"
        ].value_counts()
    )

    print("*** FECHAS ***")

    print(
        data_frame_pago_limpio[
            "fechapago"
        ].min()
    )

    print(
        data_frame_pago_limpio[
            "fechapago"
        ].max()
    )