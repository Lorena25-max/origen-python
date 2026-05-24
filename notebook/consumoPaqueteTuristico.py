import requests


def consumir_paquetes():

    url = "http://localhost:8080/paquetes"

    respuesta = requests.get(url)

    respuesta.raise_for_status()

    datos = respuesta.json()

    return datos