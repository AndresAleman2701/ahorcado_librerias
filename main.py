def mostrar_tablero(palabra_secreta, letras_adivinadas):
    tablero = ""
    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            tablero += letra + " "
        else:
            tablero += "_ "
    return tablero.strip()

def juego_ahorcado():
    print("¡Bienvenido al juego del Ahorcado!")
    
    palabra_secreta = "murcielago"  # Puedes cambiarla por cualquier palabra
    letras_adivinadas = []
    intentos_maximos = 6
    intentos = 0

    while True:
        print("\nPalabra: ", mostrar_tablero(palabra_secreta, letras_adivinadas))
        print(f"Intentos restantes: {intentos_maximos - intentos}")
        
        letra = input("Adivina una letra: ").lower()

        if len(letra) != 1 or not letra.isalpha():
            print("Por favor, introduce solo una letra.")
            continue

        if letra in letras_adivinadas:
            print("Ya adivinaste esa letra. Intenta con otra.")
            continue

        if letra in palabra_secreta:
            print("¡Bien hecho! Esa letra está en la palabra.")
            letras_adivinadas.append(letra)
        else:
            print("Lo siento, esa letra no está en la palabra.")
            letras_adivinadas.append(letra)
            intentos += 1

        # Verificar si ganó
        palabra_adivinada = True
        for letra in palabra_secreta:
            if letra not in letras_adivinadas:
                palabra_adivinada = False
                break

        if palabra_adivinada:
            print("\n¡Felicidades! Has adivinado la palabra:", palabra_secreta)
            break

        # Verificar si perdió
        if intentos >= intentos_maximos:
            print("\n¡Has perdido! La palabra era:", palabra_secreta)
            break

# Ejecutar el juego
juego_ahorcado()
