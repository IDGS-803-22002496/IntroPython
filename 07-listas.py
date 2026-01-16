'''
Una lista e una secuencia de elementos
se crea con []

'''

'''
lista1=["Dario", 33, 9.5, True, "German", 20.8]
print(lista1)
print(lista1[:])
print(lista1[2])
print(lista1[-1])
print(lista1[0:3])
print(lista1[3:])

lista1.append("Pedro")
print(lista1)
lista1.insert(2, "Ana")
print(lista1)

lista1.extend(["uno", 1.1, False])
print(lista1)

lista1.remove(33)
print(lista1)
lista1.pop()
print(lista1)

lista2=["tres", "cuatro"]
lista3=lista1+lista2
print(lista3)

print(lista2*4)
lista4=[2, 1, 5, 4, 3]
print(lista4)
lista4.sort()
print(lista4)

'''

'''
perdir al usuario que ingrese 20 numeros repetidos y sin repetir los almacene en
una lista y luego muestre la lista  ordenada de menor a mayor,
tambien nos diga cuantos son repetidos y cuantas veces se repite separarlos 
entre pares e impares

[5, 3, 2, 8, 5, 3, 2, 1, 4, 7, 9, 6, 5, 3, 2, 1, 0, 4, 6, 8, 9]

5-2
2-3
3-3
pares: [2, 8, 4, 6]
impares: [5, 3, 1, 7, 9]
'''

lista = []


for i in range(20):
    num = int(input("Ingresa un número: "))
    lista.append(num)

print("\nLista original:")
print(lista)


listaOrdenada = lista[:]
listaOrdenada.sort()

print("\nLista ordenada de menor a mayor:")
print(listaOrdenada)


repetidos = []

print("\nNúmeros repetidos y cuántas veces se repiten:")
for n in listaOrdenada:
    if listaOrdenada.count(n) > 1 and n not in repetidos:
        print(n, "-", listaOrdenada.count(n))
        repetidos.append(n)

print("\nTotal de números repetidos:")
print(len(repetidos))

pares = []
impares = []

for n in listaOrdenada:
    if n % 2 == 0 and n not in pares:
        pares.append(n)
    elif n % 2 != 0 and n not in impares:
        impares.append(n)

print("\nPares:")
print(pares)

print("\nImpares:")
print(impares)



