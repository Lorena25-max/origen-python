import pandas as pd


def limpiar_datos_pago(
        data_frame_pago_sucio
):

    data_frame_pago_limpio = (
        data_frame_pago_sucio.copy()
    )

    # Limpieza textos

    data_frame_pago_limpio["metodopago"] = (
        data_frame_pago_limpio["metodopago"]
        .astype("string")
        .str.strip()
    )

    data_frame_pago_limpio["estadopago"] = (
        data_frame_pago_limpio["estadopago"]
        .astype("string")
        .str.strip()
    )

    # Valores esperados

    valores_estado = [
        "Pagado",
        "Pendiente"
    ]

    data_frame_pago_limpio["estadopago"] = (
        data_frame_pago_limpio["estadopago"]
        .where(
            data_frame_pago_limpio["estadopago"]
            .isin(valores_estado),
            pd.NA
        )
    )

    # Limpieza numerica

    data_frame_pago_limpio["totalpagado"] = (
        pd.to_numeric(
            data_frame_pago_limpio["totalpagado"],
            errors="coerce"
        )
    )

    data_frame_pago_limpio = (
        data_frame_pago_limpio[
            data_frame_pago_limpio["totalpagado"] > 0
        ]
    )

    # Limpieza fechas

    data_frame_pago_limpio["fechapago"] = (
        pd.to_datetime(
            data_frame_pago_limpio["fechapago"]
        )
    )

    # Eliminar vacios

    columnas_obligatorias = [

        "idpago",

        "idereserva",

        "fechapago",

        "totalpagado",

        "metodopago",

        "estadopago"
    ]

    data_frame_pago_limpio = (
        data_frame_pago_limpio
        .dropna(subset=columnas_obligatorias)
    )

    return data_frame_pago_limpio