import random

from datetime import datetime, timedelta


def generar_simulacion_pagos(
        numeroSimulaciones
):

    metodos = [
        "Tarjeta",
        "Efectivo",
        "Transferencia"
    ]

    estados = [
        "Pagado",
        "Pendiente"
    ]

    fechaInicio = datetime(2026, 1, 1)

    simulaciones = []

    for _ in range(numeroSimulaciones):

        simulacion = {

            "idpago": f"P{random.randint(100,999)}",

            "idereserva": f"R{random.randint(100,999)}",

            "fechapago": (
                fechaInicio +
                timedelta(
                    days=random.randint(0,30)
                )
            ),

            "totalpagado": random.randint(
                200000,
                5000000
            ),

            "metodopago": random.choice(
                metodos
            ),

            "estadopago": random.choice(
                estados
            )
        }

        # Inyectando errores

        probabilidadError = random.random()

        if(probabilidadError < 0.2):

            simulacion["idpago"] = None

        elif(probabilidadError < 0.4):

            simulacion["totalpagado"] = -1000

        elif(probabilidadError < 0.6):

            simulacion["metodopago"] = ""

        elif(probabilidadError < 0.8):

            simulacion["estadopago"] = "Error"

        simulaciones.append(simulacion)

    return simulaciones