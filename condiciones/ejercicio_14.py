# 4. Nivel de videojuego (PSEUDOCODIGO CON VALIDACIONES)
# 1. Repetir hasta que el nivel sea valido:
#       Pedir nivel
#       Si es un numero entero, guardarlo
#       Si no, mostrar "Nivel invalido"
# 2. Repetir hasta que la respuesta de llave sea valida:
#       Pedir "Tiene llave (s/n)"
#       Si es "s" o "n", convertir a True/False
#       Si no, mostrar "Respuesta invalida"
# 3. Si nivel >= 10 Y tiene llave:
#       Imprimir "Accedes al nivel secreto"
#    Si nivel >= 10 Y NO tiene llave:
#       Imprimir "Te falta la llave"
#    Si nivel < 10:
#       Imprimir "Nivel insuficiente"

while True:
    try:
        nivel = int(input("Ingresa el nivel: "))
        break

    except ValueError:
        print("Nivel inválido")

while True:
    llave_acceso = input("¿Tienes llave? (s/n): ").lower().strip()

    if llave_acceso in ("s", "si", "sì"):
        respuesta = True
        break

    elif llave_acceso in ("n", "no"):
        respuesta = False
        break

    else:
        print("Respuesta invalida")

if nivel >= 10 and respuesta:
    print("Accedes al nivel secreto")

if nivel >= 10 and not respuesta:
    print("Te falta la llave")

if nivel < 10:
    print("Nivel insuficiente")
