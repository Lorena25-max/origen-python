import pandas as pd


def limpiar_datos_cliente(data_frame_cliente_sucio):

    data_frame_cliente_limpio = data_frame_cliente_sucio.copy()

    # Procesando textos del DF SUCIO

    # 1. Limpiando textos para eliminar espacios y mayúsculas

    data_frame_cliente_limpio["nomcliente"] = (
        data_frame_cliente_limpio["nomcliente"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    data_frame_cliente_limpio["apellido"] = (
        data_frame_cliente_limpio["apellido"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    data_frame_cliente_limpio["email"] = (
        data_frame_cliente_limpio["email"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    data_frame_cliente_limpio["estado"] = (
        data_frame_cliente_limpio["estado"]
        .astype("string")
        .str.strip()
    )

    # 2. Limpiando textos para controlar valores inesperados

    valores_esperados_estado = ["Activo", "Inactivo"]

    data_frame_cliente_limpio["estado"] = (
        data_frame_cliente_limpio["estado"].where(
            data_frame_cliente_limpio["estado"].isin(valores_esperados_estado),
            pd.NA
        )
    )

    # Limpieza de datos numéricos

    # 1. Verificar que teléfono y documento sean numéricos

    data_frame_cliente_limpio["documento"] = pd.to_numeric(
        data_frame_cliente_limpio["documento"],
        errors="coerce"
    )

    data_frame_cliente_limpio["telcliente"] = pd.to_numeric(
        data_frame_cliente_limpio["telcliente"],
        errors="coerce"
    )

    # 2. Verificar valores numéricos esperados

    data_frame_cliente_limpio = (
        data_frame_cliente_limpio[
            data_frame_cliente_limpio["documento"] > 0
        ]
    )

    data_frame_cliente_limpio = (
        data_frame_cliente_limpio[
            data_frame_cliente_limpio["telcliente"] > 999999999
        ]
    )

    # Limpieza de fechas

    # 1. Verificar que el campo sí sea fecha

    data_frame_cliente_limpio["fecha_registro"] = pd.to_datetime(
        data_frame_cliente_limpio["fecha_registro"]
    )

    # 2. Reemplazar fechas vacías por fecha default

    fecha_default = pd.to_datetime("2026-01-01")

    data_frame_cliente_limpio["fecha_registro"] = (
        data_frame_cliente_limpio["fecha_registro"]
        .fillna(fecha_default)
    )

    # Novedades de datos vacíos

    columnas_obligatorias = [
        "idecliente",
        "nomcliente",
        "apellido",
        "documento",
        "email",
        "telcliente",
        "password",
        "estado"
    ]

    data_frame_cliente_limpio = (
        data_frame_cliente_limpio
        .dropna(subset=columnas_obligatorias)
    )

    return data_frame_cliente_limpio