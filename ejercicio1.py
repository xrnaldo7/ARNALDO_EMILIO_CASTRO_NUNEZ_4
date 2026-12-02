playlist = []

def mostrar_menu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1. Agregar cancion")
    print("2. Buscar cancion")
    print("3. Eliminar cancion")
    print("4. Actualizar favoritas")
    print("5. Mostrar canciones")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    try:
        opcion = int(input("Ingrese una opcion: "))
        if opcion >= 1 and opcion <= 6:
            return opcion
        else:
            print("Error: debe ingresar una opcion entre 1 y 6.")
            return 0
    except:
        print("Error: debe ingresar un numero entero.")
        return 0

def validar_nombre(nombre):
    return len(nombre.strip()) >= 2

def validar_minutos(minutos):
    return minutos >= 2

def validar_descargas(descargas):
    return descargas > 0
 
def agregar_cancion(lista):
    nombre = input("Ingrese el nombre de la cancion: ")

    if not validar_nombre(nombre):
        print("Error: el nombre debe tener al menos 2 caracteres.")
        return

    try:
        minutos = int(input("Ingrese la duracion en minutos: "))
    except:
        print("Error: debe ingresar un numero entero para los minutos.")
        return

    if not validar_minutos(minutos):
        print("Error: la duracion debe ser mayor o igual a 2.")
        return

    try:
        descargas = int(input("Ingrese la cantidad de descargas: "))
    except:
        print("Error: debe ingresar un numero entero para las descargas.")
        return

    if not validar_descargas(descargas):
        print("Error: las descargas deben ser mayores que 0.")
        return

    cancion = {
        "nombre": nombre,
        "minutos": minutos,
        "descargas": descargas,
        "popular": False
    }

    lista.append(cancion)

    print("Cancion agregada correctamente.")

def buscar_cancion(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i

    return -1

def eliminar_cancion(lista):
    nombre = input("Ingrese el nombre de la cancion a eliminar: ")

    posicion = buscar_cancion(lista, nombre)

    if posicion != -1:
        lista.pop(posicion)
        print("Cancion eliminada correctamente.")
    else:
        print("La cancion '" + nombre + "' no se encuentra registrada.")

def opcion_buscar(lista):
    nombre = input("Ingrese el nombre de la cancion: ")

    posicion = buscar_cancion(lista, nombre)

    if posicion != -1:
        print("\nCancion encontrada.")
        print("Posicion:", posicion + 1)
        mostrar_datos(lista[posicion])
    else:
        print("La cancion no se encuentra en la playlist.")

def actualizar_populares(lista):
    for cancion in lista:
        if cancion["descargas"] > 500:
            cancion["popular"] = True
        else:
            cancion["popular"] = False

    print("Canciones populares actualizadas correctamente.")

def mostrar_datos(cancion):
    print("Nombre:", cancion["nombre"])
    print("Duracion (min):", cancion["minutos"])
    print("Descargas:", cancion["descargas"])

    if cancion["popular"]:
        print("Estado: POPULAR")
    else:
        print("Estado: ESTANDAR")

    print("--------------------------------------------")


def mostrar_canciones(lista):
    actualizar_populares(lista)

    if len(lista) == 0:
        print("La playlist esta vacia.")
    else:
        print("\n=== LISTA DE CANCIONES ===")

        for cancion in lista:
            mostrar_datos(cancion)



opcion = 0

while opcion != 6:

    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_cancion(playlist)

    elif opcion == 2:
        opcion_buscar(playlist)

    elif opcion == 3:
        eliminar_cancion(playlist)

    elif opcion == 4:
        actualizar_populares(playlist)

    elif opcion == 5:
        mostrar_canciones(playlist)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")

