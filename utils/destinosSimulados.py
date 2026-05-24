import random

from datetime import datetime


def generar_simulacion_destinos(numeroSimulaciones):

    destinos = ["Cartagena", "San Andres", "Santa Marta"]

    ciudades = ["Cartagena", "San Andres", "Santa Marta"]

    descripciones = [
        "Playa",
        "Tour",
        "Hotel"
    ]

    estados = ["Activo", "Inactivo"]

    simulaciones = []

    for _ in range(numeroSimulaciones):

        simulacion = {

            "idedestino": f"D{random.randint(100,999)}",

            "nomdestino": random.choice(destinos),

            "ciudad": random.choice(ciudades),

            "descripcion": random.choice(descripciones),

            "precio": random.randint(300000,3000000),

            "activo": random.choice(estados)
        }

        # Inyectando errores controlados

        probabilidadError = random.random()

        if(probabilidadError < 0.2):

            simulacion["idedestino"] = None

        elif(probabilidadError < 0.4):

            simulacion["nomdestino"] = ""

        elif(probabilidadError < 0.6):

            simulacion["precio"] = -1000

        elif(probabilidadError < 0.8):

            simulacion["activo"] = "Pendiente"

        simulaciones.append(simulacion)

    return simulaciones