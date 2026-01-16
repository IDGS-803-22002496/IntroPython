a = 3
b = 4

i = 0
salida = ""
suma = 0

while i < b:
    salida += str(a)
    suma += a

    if i < b - 1:
        salida += "+"

    i += 1

salida += "=" + str(suma)
print(salida)
