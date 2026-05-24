import pandas as pd


def transformar_datos_cliente(data_frame_cliente_limpio):

    # Transformación 1 (clientes activos)

    filtro1 = data_frame_cliente_limpio.query(
        "estado=='Activo'"
    )

    agrupacion1 = (
        filtro1.groupby("fecha_registro")["idecliente"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformación 2 (clientes inactivos)

    filtro2 = data_frame_cliente_limpio.query(
        "estado=='Inactivo'"
    )

    agrupacion2 = (
        filtro2.groupby("apellido")["idecliente"]
        .count()
        .reset_index(name="conteo")
    )

    # Transformación 3 (estado vs apellido)

    filtro3 = data_frame_cliente_limpio.query(
        "documento>0"
    )

    agrupacion3 = (
        filtro3.groupby(
            ["estado", "apellido"]
        )["idecliente"]
        .count()
        .reset_index(name="conteo")
    )

    agrupacion_resumen = {

        "agrupacion1": agrupacion1,

        "agrupacion2": agrupacion2,

        "agrupacion3": agrupacion3
    }

    return agrupacion_resumen