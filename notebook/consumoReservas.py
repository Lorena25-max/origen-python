import requests


def consumir_reservas():

    url = "http://localhost:8080/reservas"

    respuesta = requests.get(url)

    respuesta.raise_for_status()

    datos = respuesta.json()

    return datos