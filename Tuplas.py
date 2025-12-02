valores = (5, 10, 3, 8, 1, 12)
print("Tupla:", valores)

nuevo = int(input("Valor a agregar: "))
print("Con agregado:", valores + (nuevo,))

viejo = int(input("Valor a cambiar: "))
nuevo2 = int(input("Nuevo valor: "))
lista = list(valores)
lista[lista.index(viejo)] = nuevo2
print("Con cambio:", tuple(lista))

posicion = int(input("Posición a eliminar: "))
lista2 = list(valores)
lista2.pop(posicion)
print("Con eliminación:", tuple(lista2))

print("Valores y posiciones:")
for i in range(len(valores)):
    print(i, valores[i])

mayor = valores[0]
menor = valores[0]
suma = 0
pos_mayor = 0

for i in range(len(valores)):
    v = valores[i]
    suma = suma + v
    if v > mayor:
        mayor = v
        pos_mayor = i
    if v < menor:
        menor = v

print("Mayor:", mayor)
print("Menor:", menor)
print("Suma:", suma)
print("Posición del mayor:", pos_mayor)
