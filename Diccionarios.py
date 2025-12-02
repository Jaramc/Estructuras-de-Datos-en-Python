inventario = {"pan": 1500.0, "leche": 3200.0, "huevos": 15000.0, "arroz": 4200.0}

print("1 Agregar  2 Consultar  3 Modificar  4 Eliminar")
opcion = input("Opción: ")

if opcion == "1":
    nombre = input("Producto nuevo: ")
    if nombre not in inventario:
        inventario[nombre] = float(input("Precio: "))
elif opcion == "2":
    nombre = input("Producto: ")
    if nombre in inventario:
        print("Precio:", inventario[nombre])
elif opcion == "3":
    nombre = input("Producto: ")
    if nombre in inventario:
        inventario[nombre] = float(input("Nuevo precio: "))
elif opcion == "4":
    nombre = input("Producto: ")
    if nombre in inventario:
        del inventario[nombre]
cantidad = len(inventario)
promedio = sum(inventario.values()) / cantidad if cantidad > 0 else 0
print("Cantidad de productos:", cantidad)
print("Promedio de precios:", promedio)
