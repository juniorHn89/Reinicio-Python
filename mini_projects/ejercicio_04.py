# PSEUDOC�DIGO - Lista de compras
# 1. Crear lista vac�a
# 2. MIENTRAS el usuario quiera agregar items
#    Pedir item
#    Agregar a la lista
# 3. Mostrar todos los items de la lista
# 4. Calcular y mostrar total de items


lista = []

while True:
    item = input("Ingresa el item: ").lower()

    lista.append(item)

    agregar = input("Quieres agregar otro articulo? (s/n): ").lower()

    if agregar in ("s", "si", "sì"):
        continue

    elif agregar in ("n", "no"):
        break

    else:
        print("Respuesta no valida")

print(lista)
print(len(lista))
