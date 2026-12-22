# PSEUDOC�DIGO - Adivinar n�mero
# 1. Generar n�mero aleatorio entre 1 y 100
# 2. MIENTRAS el usuario no acierte
#    Pedir n�mero al usuario
#    SI es mayor que el secreto: imprimir 'Muy alto'
#    SI es menor que el secreto: imprimir 'Muy bajo'
# 3. Imprimir 'Acertaste'


import random

numero = random.randint(1, 100)
print("Número secreto:", numero)
num = 0
intentos = 0

while num != numero:
    try:
        num = int(input("Ingresa el numero "))
        intentos += 1

    except ValueError:
        print("Ingresa un numero valido")

        continue

    if num < numero:
        print("Muy bajo")

    elif num > numero:
        print("Muy Alto")

    else:
        print(f"Lo conseguiste en {intentos} intentos")
