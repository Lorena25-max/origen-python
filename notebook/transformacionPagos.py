import pandas as pd


def transformar_datos_pago(
        data_frame_pago_limpio
):

    # Transformacion 1

    filtro1 = (
        data_frame_pago_limpio.query(
            "estadopago=='Pagado'"
        )
    )

    agrupacion1 = (
        filtro1.groupby("fechapago")["idpago"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 2

    filtro2 = (
        data_frame_pago_limpio.query(
            "totalpagado>=1000000"
        )
    )

    agrupacion2 = (
        filtro2.groupby("metodopago")["idpago"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 3

    filtro3 = (
        data_frame_pago_limpio.query(
            "totalpagado>0"
        )
    )

    agrupacion3 = (
        filtro3.groupby(
            ["estadopago", "metodopago"]
        )["idpago"]
        .count()
        .reset_index(name="conteo")
    )

    agrupacion_resumen = {

        "agrupacion1": agrupacion1,

        "agrupacion2": agrupacion2,

        "agrupacion3": agrupacion3
    }

    return agrupacion_resumen