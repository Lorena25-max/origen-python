import requests


def consumir_clientes():

    url = "http://localhost:8080/clientes"

    respuesta = requests.get(url)

    respuesta.raise_for_status()

    datos = respuesta.json()

    return datos