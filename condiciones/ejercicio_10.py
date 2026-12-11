# 5. Entrenamiento inteligente (PSEUDOCODIGO)
# 1. Pedir energia (numero entero)
# 2. Pedir si ha comido (s/n) y convertirlo a True/False
# 3. Si energia >= 7 Y ha comido:
#       Imprimir "Entrenamiento fuerte"
#    Si energia >= 7 Y NO ha comido:
#       Imprimir "Come antes de entrenar"
#    Si energia < 7:
#       Imprimir "Descansa"
input_energia = int(input("Ingrese su nivel de energia (numero entero): "))
input_ha_comido = input("¿Ha comido? (s/n): ").strip().lower() == 's'

if input_energia >= 7 and input_ha_comido:
    print("Entrenamiento fuerte")
elif input_energia >= 7 and not input_ha_comido:
    print("Come antes de entrenar")
else:
    print("Descansa")