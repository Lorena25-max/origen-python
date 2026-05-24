import pandas as pd


def transformar_datos_reserva(
        data_frame_reserva_limpio
):

    # Transformacion 1

    filtro1 = (
        data_frame_reserva_limpio.query(
            "estado=='Confirmada'"
        )
    )

    agrupacion1 = (
        filtro1.groupby("fechareserva")["idreserva"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 2

    filtro2 = (
        data_frame_reserva_limpio.query(
            "cantidadpersonas>=4"
        )
    )

    agrupacion2 = (
        filtro2.groupby("estado")["idreserva"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 3

    filtro3 = (
        data_frame_reserva_limpio.query(
            "totalpagado>0"
        )
    )

    agrupacion3 = (
        filtro3.groupby(
            ["estado", "cantidadpersonas"]
        )["idreserva"]
        .count()
        .reset_index(name="conteo")
    )

    agrupacion_resumen = {

        "agrupacion1": agrupacion1,

        "agrupacion2": agrupacion2,

        "agrupacion3": agrupacion3
    }

    return agrupacion_resumen