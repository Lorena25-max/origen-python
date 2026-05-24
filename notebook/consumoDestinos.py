import requests


def consumir_destinos():

    url = "http://localhost:8080/destinos"

    respuesta = requests.get(url)

    respuesta.raise_for_status()

    datos = respuesta.json()

    return datos