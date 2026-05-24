import pandas as pd


def transformar_datos_paquete(
        data_frame_paquete_limpio
):

    # Transformacion 1

    filtro1 = (
        data_frame_paquete_limpio.query(
            "precio>=3000000"
        )
    )

    agrupacion1 = (
        filtro1.groupby("duracion")["idpaquete"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 2

    filtro2 = (
        data_frame_paquete_limpio.query(
            "cupos>=10"
        )
    )

    agrupacion2 = (
        filtro2.groupby("incluye")["idpaquete"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformacion 3

    filtro3 = (
        data_frame_paquete_limpio.query(
            "precio>0"
        )
    )

    agrupacion3 = (
        filtro3.groupby(
            ["duracion", "incluye"]
        )["idpaquete"]
        .count()
        .reset_index(name="conteo")
    )

    agrupacion_resumen = {

        "agrupacion1": agrupacion1,

        "agrupacion2": agrupacion2,

        "agrupacion3": agrupacion3
    }

    return agrupacion_resumen