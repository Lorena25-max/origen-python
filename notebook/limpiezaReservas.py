import pandas as pd


def limpiar_datos_reserva(
        data_frame_reserva_sucio
):

    data_frame_reserva_limpio = (
        data_frame_reserva_sucio.copy()
    )

    # Limpieza textos

    data_frame_reserva_limpio["estado"] = (

        data_frame_reserva_limpio["estado"]

        .astype("string")

        .str.strip()
    )

    # Valores esperados

    valores_estado = [

        "Confirmada",

        "Pendiente",

        "Cancelada"
    ]

    data_frame_reserva_limpio["estado"] = (

        data_frame_reserva_limpio["estado"]

        .where(
            data_frame_reserva_limpio["estado"]
            .isin(valores_estado),
            pd.NA
        )
    )

    # Limpieza numerica

    data_frame_reserva_limpio["totalpagado"] = (

        pd.to_numeric(
            data_frame_reserva_limpio["totalpagado"],
            errors="coerce"
        )
    )

    data_frame_reserva_limpio["cantidadpersonas"] = (

        pd.to_numeric(
            data_frame_reserva_limpio["cantidadpersonas"],
            errors="coerce"
        )
    )

    data_frame_reserva_limpio = (

        data_frame_reserva_limpio[
            data_frame_reserva_limpio["totalpagado"] > 0
        ]
    )

    data_frame_reserva_limpio = (

        data_frame_reserva_limpio[
            data_frame_reserva_limpio["cantidadpersonas"] > 0
        ]
    )

    # Limpieza fechas

    data_frame_reserva_limpio["fechareserva"] = (

        pd.to_datetime(
            data_frame_reserva_limpio["fechareserva"]
        )
    )

    data_frame_reserva_limpio["fechaviaje"] = (

        pd.to_datetime(
            data_frame_reserva_limpio["fechaviaje"]
        )
    )

    # Eliminar vacios

    columnas_obligatorias = [

        "idreserva",

        "idecliente",

        "idepaquete",

        "fechareserva",

        "fechaviaje",

        "totalpagado",

        "cantidadpersonas",

        "estado"
    ]

    data_frame_reserva_limpio = (

        data_frame_reserva_limpio
        .dropna(subset=columnas_obligatorias)
    )

    return data_frame_reserva_limpio