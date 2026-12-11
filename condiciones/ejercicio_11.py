# 1. Acceso a discoteca (PSEUDOCODIGO CON VALIDACIONES)
# 1. Repetir hasta que la edad sea valida:
#       Pedir edad
#       Si es un numero entero, guardarla
#       Si no, mostrar "Edad invalida"
# 2. Repetir hasta que la respuesta de DNI sea valida:
#       Pedir "Tiene DNI (s/n)"
#       Si es "s" o "n", convertir a True/False
#       Si no, mostrar "Respuesta invalida"
# 3. Si edad >= 18 Y tiene DNI:
#       Imprimir "Puedes entrar"
#    Si edad >= 18 Y NO tiene DNI:
#       Imprimir "Te falta identificacion"
#    Si edad < 18:
#       Imprimir "No puedes entrar"

while True:
    try:
        edad = int(input("Ingresa tu edad: "))
        break
    except ValueError:
        print("Edad inválida")

while True:
    respuesta = input("¿Tienes DNI? (s/n): ").strip().lower()

    if respuesta in ("s", "si", "sí"):
        tiene_dni = True
        break
    elif respuesta in ("n", "no"):
        tiene_dni = False
        break
    else:
        print("Respuesta inválida")

if edad >= 18 and tiene_dni:
    print("Puedes entrar")
elif edad >= 18 and not tiene_dni:
    print("Te falta identificación")
else:
    print("No puedes entrar")
