import random
import requests

PALABRAS_LOCALES = [
    "gato", "perro", "casa", "libro", "flor", "coche", "pelota", "raton", "mesa", "silla",
    "ventana", "puerta", "camino", "arbol", "cielo", "mar", "luz", "fuego", "agua", "tierra",
    "manzana", "escuela", "pajaro", "estrella", "montana", "camisa", "zapato", "planta", "reloj", "cuchara"
]

def obtener_palabra_random(longitud=None):
    try:
        url = "https://clientes.api.greenborn.com.ar/public-random-word?c=1&l=es"
        respuesta = requests.get(url, timeout=3)
        if respuesta.status_code == 200:
            palabra = respuesta.json()[0]
            if longitud and len(palabra) != longitud:
                return palabra_local(longitud)
            return palabra.lower()
    except:
        return palabra_local(longitud)

def palabra_local(longitud=None):
    if longitud:
        filtradas = [p for p in PALABRAS_LOCALES if len(p) == longitud]
        if filtradas:
            return random.choice(filtradas)
    return random.choice(PALABRAS_LOCALES)
