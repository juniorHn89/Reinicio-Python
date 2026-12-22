# Ejercicio 1: Crea una clase Persona con atributos nombre y edad.
# Agrega un metodo presentarse() que imprima: "Hola, soy <nombre> y tengo <edad> anos".
# Crea un objeto y llama al metodo.


class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    # Método
    def saludar(self):
        print(f"Hola,soy  {self.nombre}")


persona1 = Persona("Junior")
persona1.saludar()
