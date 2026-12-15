# 3. Compra online (PSEUDOCODIGO CON VALIDACIONES)
# 1. Repetir hasta que el saldo sea valido:
#       Pedir saldo
#       Intentar convertir a numero
#       Si falla, mostrar "Saldo invalido"
# 2. Repetir hasta que el precio sea valido:
#       Pedir precio
#       Intentar convertir a numero
#       Si falla, mostrar "Precio invalido"
# 3. Si saldo > precio:
#       Imprimir "Compra realizada"
#    Si saldo == precio:
#       Imprimir "Compra realizada"
#       Imprimir "Te quedas a 0"
#    Si saldo < precio:
#       Imprimir "Saldo insuficiente"

while True:
    try:
        saldo = int(input("Ingresa el saldo de tu cuenta: "))
        break
    except ValueError:
        print("Saldo invalido")

while True:
    try:
        precio = int(input("Ingresa el precio de la compra: "))
        break
    except ValueError:
        print("Precio invalido")

if saldo > precio:
    print("Compra realizada")
elif saldo == precio:
    print("Compra realizada")
    print("Te quedas a 0")
elif: saldo < precio:
    print("Saldo insuficiente")
