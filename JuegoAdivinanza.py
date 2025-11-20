
import random

numero_secreto = random.randint(0, 100) # Número aleatorio entre 0 y 100
cant_intents = 0
max_intents = 5
adivinado = False # Variable para poder asignarle true si se ha adivinado el número


print("¡Bienvenido al juego de adivinar el numero secreto!")

while not adivinado and cant_intents < max_intents: #TODO bucle que se repite hasta que se adivine el número // mientras no se haya adivinado
    
    entrada = input("Introduce un número entre 0 y 99: ") #TODO: el input entra como string, por ende, se castea a int
    
    numero = int(entrada) #Casteo de string a int



    if numero == numero_secreto: 
        print ("¡Felicidades! ¡Has adivinado el número secreto!")
        adivinado = True # Si se adivina el número, se cambia la variable a true para salir del bucle
    
    elif numero < numero_secreto:
        print("El número secreto es mayor. Intenta de nuevo.")
    
    else:
        print("El número secreto es menor. Intenta de nuevo.")

    cant_intents += 1 # Incrementa el contador de intentos

if max_intents == cant_intents and not adivinado:
    print(f"Lo siento, has agotado tus intentos. El número secreto era {numero_secreto}.")
