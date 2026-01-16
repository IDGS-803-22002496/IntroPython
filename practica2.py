'''
realizar un programa que nos permita realizar las operaciones basicas 
+, -, *, / utilizando una funcion para cada operacion y pedir los dos parametros,
lo primero que se visualizara sera el menu
1. suma
2. resta
3. multiplicacion
4. dividir
5. salir

Luego de realizar la  operacion debera mostrar el resultado y regresar al mismo

'''

import os

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "No se puede dividir entre cero"
    return a / b


opcion = 0

while opcion != 5:
    print("\n--- MENÚ ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 5:
        print("Fin del programa")
        break

    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))

    if opcion == 1:
        resultado = suma(num1, num2)
        print("La suma es:", resultado)

    elif opcion == 2:
        resultado = resta(num1, num2)
        print("La resta es:", resultado)

    elif opcion == 3:
        resultado = multiplicacion(num1, num2)
        print("La multiplicación es:", resultado)

    elif opcion == 4:
        resultado = division(num1, num2)
        print("La división es:", resultado)

    else:
        print("Opción no válida")
