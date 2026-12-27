# PSEUDOC�DIGO - Calificador de notas
# 1. Pedir notas del usuario (6 notas)
# 2. Calcular promedio
# 3. SI promedio >= 9: 'Excelente'
#    SI promedio >= 7: 'Bueno'
#    SI promedio >= 5: 'Regular'
#    SINO: 'Debe mejorar'
# 4. Imprimir resultado

notas = []

for i in range(6):
    nota = float(input(f"Ingresa la nota {i + 1}: "))
    notas.append(nota)

promedio = sum(notas) / len(notas)

print(f"\nTus notas son: {notas}")
print(f"Tu promedio es: {promedio:.2f}")

if promedio >= 9:
    print("Excelente")

elif promedio >= 7:
    print("Bueno")

elif promedio >= 5:
    print("Regular")

else:
    print("Debe mejorar")
