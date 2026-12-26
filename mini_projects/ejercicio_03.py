# PSEUDOC�DIGO - Tabla de multiplicar
# 1. Pedir n�mero al usuario
# 2. Para i desde 1 hasta 10
#    Calcular resultado = n�mero * i
#    Imprimir '[n�mero] x [i] = [resultado]'
num = int(input("Ingresa el numero que quieres multiplicar: "))
num_dos = int(input("Ingresa el multiplicando: "))

for i in range(1, num_dos + 1):
    resultado = num * i

    print(f"{num} x {num_dos} = {resultado}")
