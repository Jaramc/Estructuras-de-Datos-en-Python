lista = ["Ana", "Luis", "María", "Pedro", "Sofía"]

print("1) Agregar  2) Mostrar  3) Cambiar  4) Eliminar")
opcion = input("Opción: ")

if opcion == "1":
    nuevo = input("Nombre nuevo: ")
    if nuevo in lista:
        print("Ya existe.")
    else:
        lista.append(nuevo)
elif opcion == "2":
    for indice in range(len(lista)):
        print(indice, lista[indice])
elif opcion == "3":
    cambiar = input("Nombre a cambiar: ")
    if cambiar in lista:
        nuevo = input("Nuevo nombre: ")
        if nuevo in lista and nuevo != cambiar:
            print("Duplicado no permitido.")
        else:
            lista[lista.index(cambiar)] = nuevo
    else:
        print("No se encontró.")
elif opcion == "4":
    posicion_texto = input("Posición a eliminar: ")
    if posicion_texto.isdigit():
        posicion = int(posicion_texto)
        if 0 <= posicion < len(lista):
            lista.pop(posicion)
        else:
            print("Posición inválida.")
    else:
        print("Debe ser número.")
else:
    print("Opción no válida.")

print("Lista final:", lista)
