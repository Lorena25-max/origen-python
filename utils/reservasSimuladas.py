import random

from datetime import datetime, timedelta


def generar_simulacion_reservas(
        numeroSimulaciones
):

    estados = [
        "Confirmada",
        "Pendiente",
        "Cancelada"
    ]

    fechaInicio = datetime(2026, 1, 1)

    simulaciones = []

    for _ in range(numeroSimulaciones):

        fecha_reserva = (
            fechaInicio +
            timedelta(
                days=random.randint(0,30)
            )
        )

        fecha_viaje = (
            fecha_reserva +
            timedelta(
                days=random.randint(1,60)
            )
        )

        simulacion = {

            "idreserva": f"R{random.randint(100,999)}",

            "idecliente": f"C{random.randint(100,999)}",

            "idepaquete": f"PT{random.randint(100,999)}",

            "fechareserva": fecha_reserva,

            "fechaviaje": fecha_viaje,

            "totalpagado": random.randint(
                500000,
                10000000
            ),

            "cantidadpersonas": random.randint(
                1,
                8
            ),

            "estado": random.choice(
                estados
            )
        }

        # Inyectando errores

        probabilidadError = random.random()

        if(probabilidadError < 0.2):

            simulacion["idreserva"] = None

        elif(probabilidadError < 0.4):

            simulacion["totalpagado"] = -1000

        elif(probabilidadError < 0.6):

            simulacion["cantidadpersonas"] = -2

        elif(probabilidadError < 0.8):

            simulacion["estado"] = "Error"

        simulaciones.append(simulacion)

    return simulaciones