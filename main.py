import pandas as pd


# =========================================
# CLIENTES
# =========================================

from utils.clientesSimulados import (
    generar_simulacion_clientes
)

from notebook.limpiezaClientes import (
    limpiar_datos_cliente
)

from notebook.transformacionClientes import (
    transformar_datos_cliente
)


# =========================================
# DESTINOS
# =========================================

from utils.destinosSimulados import (
    generar_simulacion_destinos
)

from notebook.limpiezaDestinos import (
    limpiar_datos_destino
)

from notebook.transformacionDestinos import (
    transformar_datos_destino
)

#PAGOS
from utils.pagosSimulados import (
    generar_simulacion_pagos
)

from notebook.limpiezaPagos import (
    limpiar_datos_pago
)

from notebook.transformacionPagos import (
    transformar_datos_pago
)

#PAQUETE TURISTICO
from utils.paqueteTuristicoSimulados import (
    generar_simulacion_paquetes
)

from notebook.limpiezaPaqueteTuristico import (
    limpiar_datos_paquete
)

from notebook.transformacionPaqueteTuristico import (
    transformar_datos_paquete
)

#RESERVAS
from utils.reservasSimuladas import (
    generar_simulacion_reservas
)

from notebook.limpiezaReservas import (
    limpiar_datos_reserva
)

from notebook.transformacionReservas import (
    transformar_datos_reserva
)

# =========================================
# GRAFICACION GENERAL
# =========================================

from notebook.graficacionClientes import (
    graficar_lineas,
    graficar_barras,
    graficar_torta,
    graficar_mapa_calor
)


# =========================================
# CLIENTES
# =========================================

datos_tabla_clientes = (
    generar_simulacion_clientes(50)
)

data_frame_clientes = pd.DataFrame(
    datos_tabla_clientes
)

data_frame_limpio_clientes = (
    limpiar_datos_cliente(
        data_frame_clientes
    )
)

agrupaciones_clientes = (
    transformar_datos_cliente(
        data_frame_limpio_clientes
    )
)


# GRAFICO LINEAS CLIENTES

graficar_lineas(

    agrupaciones_clientes["agrupacion1"],

    columna_eje_x="fecha_registro",

    columna_eje_y="conteo",

    titulo="Clientes activos por fecha",

    nombre_archivo="lineas_clientes_fecha.png"
)


# GRAFICO BARRAS CLIENTES

graficar_barras(

    agrupaciones_clientes["agrupacion2"],

    columna_categorias="apellido",

    columna_valores="conteo",

    titulo="Clientes inactivos por apellido",

    nombre_archivo="barras_clientes_apellido.png"
)


# GRAFICO TORTA CLIENTES

graficar_torta(

    agrupaciones_clientes["agrupacion2"],

    columna_etiquetas="apellido",

    columna_valores="conteo",

    titulo="Proporcion clientes por apellido",

    nombre_archivo="torta_clientes_apellido.png"
)


# MAPA CALOR CLIENTES

graficar_mapa_calor(

    agrupaciones_clientes["agrupacion3"],

    columna_filas="estado",

    columna_columnas="apellido",

    columna_valores="conteo",

    titulo="Clientes por estado y apellido",

    nombre_archivo="mapa_calor_clientes.png"
)


# =========================================
# DESTINOS
# =========================================

datos_tabla_destinos = (
    generar_simulacion_destinos(50)
)

data_frame_destinos = pd.DataFrame(
    datos_tabla_destinos
)

data_frame_limpio_destinos = (
    limpiar_datos_destino(
        data_frame_destinos
    )
)

agrupaciones_destinos = (
    transformar_datos_destino(
        data_frame_limpio_destinos
    )
)


# GRAFICO LINEAS DESTINOS

graficar_lineas(

    agrupaciones_destinos["agrupacion1"],

    columna_eje_x="ciudad",

    columna_eje_y="conteo",

    titulo="Destinos activos por ciudad",

    nombre_archivo="lineas_destinos_ciudad.png"
)


# GRAFICO BARRAS DESTINOS

graficar_barras(

    agrupaciones_destinos["agrupacion2"],

    columna_categorias="nomdestino",

    columna_valores="conteo",

    titulo="Destinos con precio alto",

    nombre_archivo="barras_destinos.png"
)


# GRAFICO TORTA DESTINOS

graficar_torta(

    agrupaciones_destinos["agrupacion2"],

    columna_etiquetas="nomdestino",

    columna_valores="conteo",

    titulo="Proporcion destinos costosos",

    nombre_archivo="torta_destinos.png"
)


# MAPA CALOR DESTINOS

graficar_mapa_calor(

    agrupaciones_destinos["agrupacion3"],

    columna_filas="activo",

    columna_columnas="ciudad",

    columna_valores="conteo",

    titulo="Destinos por estado y ciudad",

    nombre_archivo="mapa_calor_destinos.png"
)


print("Proceso terminado correctamente")

# =========================================
# PAGOS
# =========================================

datos_tabla_pagos = (
    generar_simulacion_pagos(50)
)

data_frame_pagos = pd.DataFrame(
    datos_tabla_pagos
)

data_frame_limpio_pagos = (
    limpiar_datos_pago(
        data_frame_pagos
    )
)

agrupaciones_pagos = (
    transformar_datos_pago(
        data_frame_limpio_pagos
    )
)


# GRAFICO LINEAS PAGOS

graficar_lineas(

    agrupaciones_pagos["agrupacion1"],

    columna_eje_x="fechapago",

    columna_eje_y="conteo",

    titulo="Pagos realizados por fecha",

    nombre_archivo="lineas_pagos_fecha.png"
)


# GRAFICO BARRAS PAGOS

graficar_barras(

    agrupaciones_pagos["agrupacion2"],

    columna_categorias="metodopago",

    columna_valores="conteo",

    titulo="Pagos altos por metodo",

    nombre_archivo="barras_pagos_metodo.png"
)


# GRAFICO TORTA PAGOS

graficar_torta(

    agrupaciones_pagos["agrupacion2"],

    columna_etiquetas="metodopago",

    columna_valores="conteo",

    titulo="Proporcion pagos altos",

    nombre_archivo="torta_pagos_metodo.png"
)


# MAPA CALOR PAGOS

graficar_mapa_calor(

    agrupaciones_pagos["agrupacion3"],

    columna_filas="estadopago",

    columna_columnas="metodopago",

    columna_valores="conteo",

    titulo="Pagos por estado y metodo",

    nombre_archivo="mapa_calor_pagos.png"
)

# =========================================
# PAQUETES TURISTICOS
# =========================================

datos_tabla_paquetes = (
    generar_simulacion_paquetes(50)
)

data_frame_paquetes = pd.DataFrame(
    datos_tabla_paquetes
)

data_frame_limpio_paquetes = (
    limpiar_datos_paquete(
        data_frame_paquetes
    )
)

agrupaciones_paquetes = (
    transformar_datos_paquete(
        data_frame_limpio_paquetes
    )
)


# GRAFICO LINEAS PAQUETES

graficar_lineas(

    agrupaciones_paquetes["agrupacion1"],

    columna_eje_x="duracion",

    columna_eje_y="conteo",

    titulo="Paquetes costosos por duracion",

    nombre_archivo="lineas_paquetes_duracion.png"
)


# GRAFICO BARRAS PAQUETES

graficar_barras(

    agrupaciones_paquetes["agrupacion2"],

    columna_categorias="incluye",

    columna_valores="conteo",

    titulo="Paquetes con cupos altos",

    nombre_archivo="barras_paquetes_incluye.png"
)


# GRAFICO TORTA PAQUETES

graficar_torta(

    agrupaciones_paquetes["agrupacion2"],

    columna_etiquetas="incluye",

    columna_valores="conteo",

    titulo="Proporcion paquetes",

    nombre_archivo="torta_paquetes_incluye.png"
)


# MAPA CALOR PAQUETES

graficar_mapa_calor(

    agrupaciones_paquetes["agrupacion3"],

    columna_filas="duracion",

    columna_columnas="incluye",

    columna_valores="conteo",

    titulo="Paquetes por duracion e incluye",

    nombre_archivo="mapa_calor_paquetes.png"
)

# =========================================
# RESERVAS
# =========================================

datos_tabla_reservas = (
    generar_simulacion_reservas(50)
)

data_frame_reservas = pd.DataFrame(
    datos_tabla_reservas
)

data_frame_limpio_reservas = (
    limpiar_datos_reserva(
        data_frame_reservas
    )
)

agrupaciones_reservas = (
    transformar_datos_reserva(
        data_frame_limpio_reservas
    )
)


# GRAFICO LINEAS RESERVAS

graficar_lineas(

    agrupaciones_reservas["agrupacion1"],

    columna_eje_x="fechareserva",

    columna_eje_y="conteo",

    titulo="Reservas confirmadas por fecha",

    nombre_archivo="lineas_reservas_fecha.png"
)


# GRAFICO BARRAS RESERVAS

graficar_barras(

    agrupaciones_reservas["agrupacion2"],

    columna_categorias="estado",

    columna_valores="conteo",

    titulo="Reservas grupales por estado",

    nombre_archivo="barras_reservas_estado.png"
)


# GRAFICO TORTA RESERVAS

graficar_torta(

    agrupaciones_reservas["agrupacion2"],

    columna_etiquetas="estado",

    columna_valores="conteo",

    titulo="Proporcion reservas",

    nombre_archivo="torta_reservas_estado.png"
)


# MAPA CALOR RESERVAS

graficar_mapa_calor(

    agrupaciones_reservas["agrupacion3"],

    columna_filas="estado",

    columna_columnas="cantidadpersonas",

    columna_valores="conteo",

    titulo="Reservas por estado y personas",

    nombre_archivo="mapa_calor_reservas.png"
)