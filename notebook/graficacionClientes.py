# Se importa matplotlib para crear gráficos
import matplotlib.pyplot as plt

# Se importa seaborn para el mapa de calor
import seaborn as sns

# Se importa os para manejar carpetas y rutas
import os


# Ruta de guardado en React
RUTA_ASSETS = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "origen-travel",
    "public",
    "graficos"
)


def crear_ruta_si_no_existe(ruta_destino):

    os.makedirs(ruta_destino, exist_ok=True)


def graficar_lineas(
        datos_agrupados,
        columna_eje_x,
        columna_eje_y,
        titulo="Grafico de lineas",
        nombre_archivo="lineas_clientes.png",
        ruta_destino=RUTA_ASSETS
):

    crear_ruta_si_no_existe(ruta_destino)

    if datos_agrupados.empty:

        print("No hay datos para generar el gráfico de líneas")

        return

    figura, area_dibujo = plt.subplots(figsize=(10, 5))

    area_dibujo.plot(
        datos_agrupados[columna_eje_x],
        datos_agrupados[columna_eje_y],
        marker="o"
    )

    area_dibujo.set_title(titulo)

    area_dibujo.set_xlabel(columna_eje_x)

    area_dibujo.set_ylabel(columna_eje_y)

    plt.xticks(rotation=45)

    plt.tight_layout()

    ruta_completa = os.path.join(
        ruta_destino,
        nombre_archivo
    )

    figura.savefig(ruta_completa)

    plt.close(figura)

    print(f"Grafico guardado en: {ruta_completa}")


def graficar_barras(
        datos_agrupados,
        columna_categorias,
        columna_valores,
        titulo="Grafico de barras",
        nombre_archivo="barras_clientes.png",
        ruta_destino=RUTA_ASSETS
):

    crear_ruta_si_no_existe(ruta_destino)

    if datos_agrupados.empty:

        print("No hay datos para generar el gráfico de barras")

        return

    figura, area_dibujo = plt.subplots(figsize=(10, 5))

    area_dibujo.bar(
        datos_agrupados[columna_categorias],
        datos_agrupados[columna_valores]
    )

    area_dibujo.set_title(titulo)

    area_dibujo.set_xlabel(columna_categorias)

    area_dibujo.set_ylabel(columna_valores)

    plt.xticks(rotation=45)

    plt.tight_layout()

    ruta_completa = os.path.join(
        ruta_destino,
        nombre_archivo
    )

    figura.savefig(ruta_completa)

    plt.close(figura)

    print(f"Grafico guardado en: {ruta_completa}")


def graficar_torta(
        datos_agrupados,
        columna_etiquetas,
        columna_valores,
        titulo="Grafico de torta",
        nombre_archivo="torta_clientes.png",
        ruta_destino=RUTA_ASSETS
):

    crear_ruta_si_no_existe(ruta_destino)

    if datos_agrupados.empty:

        print("No hay datos para generar el gráfico de torta")

        return

    figura, area_dibujo = plt.subplots(figsize=(8, 8))

    area_dibujo.pie(
        datos_agrupados[columna_valores],
        labels=datos_agrupados[columna_etiquetas],
        autopct="%1.1f%%"
    )

    area_dibujo.set_title(titulo)

    plt.tight_layout()

    ruta_completa = os.path.join(
        ruta_destino,
        nombre_archivo
    )

    figura.savefig(ruta_completa)

    plt.close(figura)

    print(f"Grafico guardado en: {ruta_completa}")


def graficar_mapa_calor(
        datos_agrupados,
        columna_filas,
        columna_columnas,
        columna_valores,
        titulo="Mapa de calor",
        nombre_archivo="mapa_calor_clientes.png",
        ruta_destino=RUTA_ASSETS
):

    crear_ruta_si_no_existe(ruta_destino)

    if datos_agrupados.empty:

        print("No hay datos para generar el mapa de calor")

        return

    tabla_pivote = datos_agrupados.pivot_table(
        index=columna_filas,
        columns=columna_columnas,
        values=columna_valores,
        aggfunc="sum",
        fill_value=0
    )

    figura, area_dibujo = plt.subplots(figsize=(10, 6))

    sns.heatmap(
        tabla_pivote,
        annot=True,
        fmt=".0f",
        ax=area_dibujo,
        linewidths=0.5,
        linecolor="gray"
    )

    area_dibujo.set_title(titulo)

    plt.xticks(rotation=45)

    plt.tight_layout()

    ruta_completa = os.path.join(
        ruta_destino,
        nombre_archivo
    )

    figura.savefig(ruta_completa)

    plt.close(figura)

    print(f"Mapa de calor guardado en: {ruta_completa}")