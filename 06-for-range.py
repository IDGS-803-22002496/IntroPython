range(20)  # 0 a 19
range(5, 20) #5 a 19
range(5, 20, 2)  #5 a 19 pausa en 2

for i in range(5):
    print("iteración", i)


'''
pedir un numero al usuario mostrar la tabla de multiplicación del numero
7 x 1= 7
7 x 2= 14
.
.
7 x 10=70
'''

numero = int(input("Ingresa un número: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)
