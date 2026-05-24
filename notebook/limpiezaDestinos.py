import pandas as pd


def limpiar_datos_destino(data_frame_destino_sucio):

    data_frame_destino_limpio = (
        data_frame_destino_sucio.copy()
    )

    # Limpieza textos

    data_frame_destino_limpio["nomdestino"] = (
        data_frame_destino_limpio["nomdestino"]
        .astype("string")
        .str.strip()
    )

    data_frame_destino_limpio["ciudad"] = (
        data_frame_destino_limpio["ciudad"]
        .astype("string")
        .str.strip()
    )

    data_frame_destino_limpio["descripcion"] = (
        data_frame_destino_limpio["descripcion"]
        .astype("string")
        .str.strip()
    )

    data_frame_destino_limpio["activo"] = (
        data_frame_destino_limpio["activo"]
        .astype("string")
        .str.strip()
    )

    # Valores esperados

    valores_esperados = [
        "Activo",
        "Inactivo"
    ]

    data_frame_destino_limpio["activo"] = (
        data_frame_destino_limpio["activo"]
        .where(
            data_frame_destino_limpio["activo"]
            .isin(valores_esperados),
            pd.NA
        )
    )

    # Limpieza numérica

    data_frame_destino_limpio["precio"] = (
        pd.to_numeric(
            data_frame_destino_limpio["precio"],
            errors="coerce"
        )
    )

    data_frame_destino_limpio = (
        data_frame_destino_limpio[
            data_frame_destino_limpio["precio"] > 0
        ]
    )

    # Eliminar vacíos

    columnas_obligatorias = [
        "idedestino",
        "nomdestino",
        "ciudad",
        "descripcion",
        "precio",
        "activo"
    ]

    data_frame_destino_limpio = (
        data_frame_destino_limpio
        .dropna(subset=columnas_obligatorias)
    )

    return data_frame_destino_limpio