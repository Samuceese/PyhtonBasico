cadena = input("Dime una frase:")

print("La longitud de la cadena es: " + str(len(cadena)))

print("El número de espacios en blanco es: " + str(cadena.count(" ")))

print("La cadena en mayúsculas es: " + cadena.upper())

print("La cadena duplicada es: " + cadena * 2)

for i in range(len(cadena.split())):
    print(f"{i+1}. {cadena.split()[i]}")
