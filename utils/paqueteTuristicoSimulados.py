import random


def generar_simulacion_paquetes(
        numeroSimulaciones
):

    paquetes = [
        "Plan Caribe",
        "Plan Familiar",
        "Plan Premium"
    ]

    duraciones = [
        "3 dias",
        "5 dias",
        "7 dias"
    ]

    incluye = [
        "Hotel",
        "Vuelo",
        "Desayuno"
    ]

    simulaciones = []

    for _ in range(numeroSimulaciones):

        simulacion = {

            "idpaquete": f"PT{random.randint(100,999)}",

            "nompaquete": random.choice(
                paquetes
            ),

            "idedestino": f"D{random.randint(100,999)}",

            "duracion": random.choice(
                duraciones
            ),

            "precio": random.randint(
                500000,
                7000000
            ),

            "cupos": random.randint(
                1,
                50
            ),

            "incluye": random.choice(
                incluye
            )
        }

        # Inyectando errores

        probabilidadError = random.random()

        if(probabilidadError < 0.2):

            simulacion["idpaquete"] = None

        elif(probabilidadError < 0.4):

            simulacion["precio"] = -1000

        elif(probabilidadError < 0.6):

            simulacion["cupos"] = -5

        elif(probabilidadError < 0.8):

            simulacion["nompaquete"] = ""

        simulaciones.append(simulacion)

    return simulaciones