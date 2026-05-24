import pandas as pd


def transformar_datos_destino(
        data_frame_destino_limpio
):

    # Transformacion 1

    filtro1 = (
        data_frame_destino_limpio.query(
            "activo=='Activo'"
        )
    )

    agrupacion1 = (
        filtro1.groupby("ciudad")["idedestino"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 2

    filtro2 = (
        data_frame_destino_limpio.query(
            "precio>=1000000"
        )
    )

    agrupacion2 = (
        filtro2.groupby("nomdestino")["idedestino"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 3

    filtro3 = (
        data_frame_destino_limpio.query(
            "precio>0"
        )
    )

    agrupacion3 = (
        filtro3.groupby(
            ["activo", "ciudad"]
        )["idedestino"]
        .count()
        .reset_index(name="conteo")
    )

    agrupacion_resumen = {

        "agrupacion1": agrupacion1,

        "agrupacion2": agrupacion2,

        "agrupacion3": agrupacion3
    }

    return agrupacion_resumen