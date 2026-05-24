import requests


def consumir_pagos():

    url = "http://localhost:8080/pagos"

    respuesta = requests.get(url)

    respuesta.raise_for_status()

    datos = respuesta.json()

    return datos