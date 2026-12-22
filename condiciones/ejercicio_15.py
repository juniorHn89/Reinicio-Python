# 5. Entrenamiento inteligente (PSEUDOCODIGO CON VALIDACIONES)
# 1. Repetir hasta que la energia sea valida:
#       Pedir energia (0-10)
#       Si es un numero entero entre 0 y 10, guardarla
#       Si no, mostrar "Energia invalida"
# 2. Repetir hasta que la respuesta de comida sea valida:
#       Pedir "Ha comido (s/n)"
#       Si es "s" o "n", convertir a True/False
#       Si no, mostrar "Respuesta invalida"
# 3. Si energia >= 7 Y ha comido:
#       Imprimir "Entrenamiento fuerte"
#    Si energia >= 7 Y NO ha comido:
#       Imprimir "Come antes de entrenar"
#    Si energia < 7:
#       Imprimir "Descansa"
while True:
    try:
        energia = int(input("Cuanto tienes de Energia? : "))

    except ValueError:
        print("Energia insuficiente")

while True:
        
    if energia == 10:
        respuesta = True
    break

    elif energia < 10:
        respuesta = False
    break

    print("Energia insuficiente")
