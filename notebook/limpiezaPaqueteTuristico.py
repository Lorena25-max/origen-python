import pandas as pd


def limpiar_datos_paquete(
        data_frame_paquete_sucio
):

    data_frame_paquete_limpio = (
        data_frame_paquete_sucio.copy()
    )

    # Limpieza textos

    data_frame_paquete_limpio["nompaquete"] = (
        data_frame_paquete_limpio["nompaquete"]
        .astype("string")
        .str.strip()
    )

    data_frame_paquete_limpio["duracion"] = (
        data_frame_paquete_limpio["duracion"]
        .astype("string")
        .str.strip()
    )

    data_frame_paquete_limpio["incluye"] = (
        data_frame_paquete_limpio["incluye"]
        .astype("string")
        .str.strip()
    )

    # Limpieza numerica

    data_frame_paquete_limpio["precio"] = (
        pd.to_numeric(
            data_frame_paquete_limpio["precio"],
            errors="coerce"
        )
    )

    data_frame_paquete_limpio["cupos"] = (
        pd.to_numeric(
            data_frame_paquete_limpio["cupos"],
            errors="coerce"
        )
    )

    data_frame_paquete_limpio = (
        data_frame_paquete_limpio[
            data_frame_paquete_limpio["precio"] > 0
        ]
    )

    data_frame_paquete_limpio = (
        data_frame_paquete_limpio[
            data_frame_paquete_limpio["cupos"] > 0
        ]
    )

    # Eliminar vacios

    columnas_obligatorias = [

        "idpaquete",

        "nompaquete",

        "idedestino",

        "duracion",

        "precio",

        "cupos",

        "incluye"
    ]

    data_frame_paquete_limpio = (
        data_frame_paquete_limpio
        .dropna(subset=columnas_obligatorias)
    )

    return data_frame_paquete_limpio