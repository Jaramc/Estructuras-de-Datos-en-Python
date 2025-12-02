# Listas
Qué son:
Son colecciones ordenadas y mutables de elementos, indexadas desde 0, que pueden contener datos de cualquier tipo.

Por qué son mutables:
Porque después de creadas se pueden cambiar sus elementos, agregar nuevos o eliminarlos sin crear una nueva lista; los métodos como append, pop o sort modifican el objeto existente.

Situaciones donde resultan útiles:
Cuando se necesita una secuencia que pueda crecer, reducirse o modificarse: listas de alumnos, tareas, productos, resultados de cálculos, etc.


numeros = [10, 20, 30]
print(numeros[0])      # 10
numeros[1] = 25        # [10, 25, 30]
del numeros[2]         # [10, 25]
print(numeros)


# Tuplas
Qué son:
Son colecciones ordenadas de elementos, similares a las listas, pero inmutables: no se pueden cambiar después de crearse.

Por qué son inmutables:
Porque están diseñadas para representar datos fijos; una vez creada la tupla, su contenido no se puede modificar, lo que permite usarlas como claves en diccionarios y da más seguridad sobre que esos datos no cambiarán.

Situaciones donde resultan útiles:
Para representar datos constantes (coordenadas, fechas, parámetros fijos), o devolver varios valores que no se pretenden modificar.

punto = (3, 5, 7)
print(punto[0])    # 3
for valor in punto:
    print(valor)

# Diccionarios
Qué son y cómo almacenan la información:
Son colecciones de pares clave:valor. Cada clave es única y se usa para acceder rápidamente a su valor. Internamente usan una tabla hash para ubicar el valor a partir de la clave.
Diferencias clave frente a listas y tuplas:
No se accede por posición, sino por clave.
Las claves son únicas; reasignar una clave sobrescribe el valor.
El orden depende de la inserción (se conserva desde Python 3.7), pero el concepto central es la asociación clave→valor, no la posición.

precios = {"pan": 1500, "leche": 3000}
precios["huevos"] = 5000
print(precios["leche"])
precios["pan"] = 1800
del precios["huevos"]
print(precios)

# match-case
Es una estructura de control de coincidencia de patrones (pattern matching) introducida en Python 3.10, similar a un switch mejorado.
Para qué se usa:
Para comparar un valor contra varios patrones y ejecutar código distinto según el caso; permite no solo igualdad simple, sino patrones más complejos (estructuras, tipos, etc., en versiones más avanzadas de uso).

opcion = input("Ingresa una opción (1, 2 o 3): ")
match opcion:
    case "1":
        print("Opción 1 seleccionada")
    case "2":
        print("Opción 2 seleccionada")
    case "3":
        print("Opción 3 seleccionada")
    case _:
        print("Opción no válida")

# Diferencias frente a if y elif:

Agrupa todos los casos sobre una misma expresión de forma más clara y compacta.

Permite patrones más expresivos (no solo condiciones booleanas).

Suele ser más legible cuando hay muchas ramas sobre el mismo valor.

Situaciones donde usarlo puede ser más claro:
Menús de opciones, manejo de estados, procesamiento de comandos, selección de acciones según un mismo valor (por ejemplo, una tecla, un código, un tipo de mensaje).