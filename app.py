import random

class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

personas = []

def menu():
    opcion = 0

    while opcion != 3:
        print("\n1. Almacenar una persona.")
        print("2. Hacer sorteo.")
        print("3. Salir del programa.")

        opcion = int(input("Introduce una opción válida: "))

        if opcion == 1:
            nombre = input("Introduce el nombre de la persona nueva: ")
            personas.append(Persona(nombre))

        elif opcion == 2:
            if len(personas) == 0:
                print("No hay personas almacenadas para hacer el sorteo.")
            else:
                random_num = random.randint(0, len(personas) - 1)
                print("La persona elegida es: " + personas[random_num].nombre)

        elif opcion == 3:
            print("Saliendo...")
            break

        else:
            print("Introduce una opción válida.")

menu()