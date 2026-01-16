import os

def funcion1():
    os.system("cls")
    print("IDGS803 - Desarrollo web profesional")

def funcion2(nombre):
    print("hola", nombre)

def funcion3(num1, num2):
    suma= num1 + num2
    return suma

funcion1()
funcion2("Juan Perez")
resultado= funcion3(2,3)

if __name__ == "__main__":
    print("Ejecuttando el modulo 05-funciones.py")
    main()
    