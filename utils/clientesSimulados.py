import random

from datetime import datetime, timedelta


def generar_simulacion_clientes(numeroSimulaciones):

    nombres = ["Lorena", "Daniel", "Camila"]
    apellidos = ["Ruiz", "Perez", "Gomez"]
    estados = ["Activo", "Inactivo"]

    fechaInicio = datetime(2026, 1, 1)

    simulaciones = []

    for _ in range(numeroSimulaciones):

        simulacion = {

            "idecliente": f"C{random.randint(100,999)}",

            "nomcliente": random.choice(nombres),

            "apellido": random.choice(apellidos),

            "documento": str(random.randint(10000000,99999999)),

            "email": f"cliente{random.randint(1,100)}@gmail.com",

            "telcliente": str(random.randint(3000000000,3999999999)),

            "password": f"pass{random.randint(100,999)}",

            "fecha_registro": fechaInicio + timedelta(days=random.randint(0,30)),

            "estado": random.choice(estados)
        }

        # Inyectando errores controlados

        probabilidadError = random.random()

        if(probabilidadError < 0.2):

            simulacion["idecliente"] = None

        elif(probabilidadError < 0.4):

            simulacion["nomcliente"] = ""

        elif(probabilidadError < 0.6):

            simulacion["email"] = "correo_malo"

        elif(probabilidadError < 0.8):

            simulacion["telcliente"] = "123"

        elif(probabilidadError < 0.9):

            simulacion["estado"] = "Pendiente"

        simulaciones.append(simulacion)

    return simulaciones