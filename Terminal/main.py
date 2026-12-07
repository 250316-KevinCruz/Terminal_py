"""Punto de entrada y menú interactivo del sistema de la terminal."""

from modelos import Pasajero, Ruta, Autobus, Conductor, Equipaje, Salida
from estructuras import MatrizAndenes, ListaSimple, ListaDoble, ListaCircular, Cola, Pila
from ordenamiento import quicksort, ordenar_insercion

andenes = MatrizAndenes()
rutas = ListaDoble()
autobuses = ListaSimple()
conductores = ListaCircular()
pasajeros = Cola()
equipajes = Pila()
salidas = ListaDoble()

# Datos de ejemplo que se cargan al iniciar el programa.
rutas.agregar(Ruta("R03", "Tulancingo", "12:00"))
rutas.agregar(Ruta("R01", "Pachuca", "08:00"))
rutas.agregar(Ruta("R02", "Mexico", "10:00"))

autobuses.agregar(Autobus("BUS-03", 40, "R03")) #los numeros son la capacidad de pasajeros
autobuses.agregar(Autobus("BUS-01", 35, "R01"))
autobuses.agregar(Autobus("BUS-02", 40, "R02"))

conductores.agregar(Conductor("C01", "Carlos")) #C01 es una identificacion
conductores.agregar(Conductor("C02", "Ana"))
conductores.agregar(Conductor("C03", "Luis"))

pasajeros.agregar(Pasajero("P01", "Pedro", "Pachuca")) #este tiene un identificador que es el primero, despues el nombre, y su destino
pasajeros.agregar(Pasajero("P02", "Maria", "Tulancingo"))
pasajeros.agregar(Pasajero("P03", "Jose", "Mexico"))
pasajeros.agregar(Pasajero("P04", "Laura", "Pachuca"))

equipajes.agregar(Equipaje("E01", "Pedro")) #lo primero tambien es un identificador de la maleta
equipajes.agregar(Equipaje("E02", "Maria"))
equipajes.agregar(Equipaje("E03", "Jose"))
equipajes.agregar(Equipaje("E04", "Laura"))

#Asignar autobuses a los andenes
andenes.asignar(0, 0, "BUS-03") #el primer cero indica la fila de la matriz, el segundo la columna y el tercero el autobus que ocupara el espacio
andenes.asignar(0, 1, "BUS-01")
andenes.asignar(0, 2, "BUS-02")

salidas.agregar(Salida("BUS-03", "R03", "12:00"))
salidas.agregar(Salida("BUS-01", "R01", "08:00"))
salidas.agregar(Salida("BUS-02", "R02", "10:00"))

# Buscar una ruta por destino
def buscar_ruta(destino):
    
    
    """Busca una ruta por destino, sin distinguir entre mayúsculas y minúsculas."""
    actual = rutas.inicio
    while actual is not None:
        if actual.dato.destino.lower() == destino.lower():
            return actual.dato
        actual = actual.siguiente
    return None

# Buscar una ruta por identificacion
def buscar_ruta_id(identificacion):
    
    """Busca una ruta por su identificador y devuelve el objeto encontrado."""
    
    actual = rutas.inicio
    while actual is not None:
        if actual.dato.identificacion == identificacion:
            return actual.dato
        actual = actual.siguiente
    return None

# Buscar un autobus por ruta
def buscar_autobus(identificacion_ruta):
    
    """Busca el primer autobús asociado al identificador de ruta indicado."""
    
    actual = autobuses.inicio
    while actual is not None:
        if actual.dato.ruta == identificacion_ruta:
            return actual.dato
        actual = actual.siguiente
    return None

# Mostrar la informacion de la terminal
def mostrar_datos():
    
    """Imprime el contenido actual de las rutas, listas, cola, pila y andenes."""
    
    print("\n--- RUTAS ---")
    rutas.mostrar_adelante()

    print("\n--- AUTOBUSES ---")
    autobuses.mostrar()

    print("\n--- CONDUCTORES ---")
    conductores.mostrar()

    print("\n--- ANDENES ---")
    andenes.mostrar()

    print("\n--- PASAJEROS EN ESPERA ---")
    actual = pasajeros.frente

    while actual is not None:
        print(actual.dato.identificacion, actual.dato.nombre,
        actual.dato.destino)
        actual = actual.siguiente

    print("\n--- EQUIPAJES ---")
    actual = equipajes.tope

    while actual is not None:
        print(actual.dato.identificacion, actual.dato.pasajero)
        actual = actual.siguiente

    print("\n--- SALIDAS REALIZADAS ---")
    actual = salidas.inicio

    while actual is not None:
        print(actual.dato.autobus, actual.dato.ruta,
        actual.dato.horario)
        actual = actual.siguiente


# Registrar un pasajero
def registrar_pasajero():
    
    """Solicita los datos de una persona y la agrega a la cola de espera."""
    
    identificacion = input("Identificacion: ")
    nombre = input("Nombre: ")
    destino = input("Destino: ")

    pasajeros.agregar(Pasajero(identificacion, nombre, destino))

    print("Pasajero registrado correctamente.")


# Registrar una ruta
def registrar_ruta():
    
    """Solicita los datos de una ruta y la agrega a la lista de rutas."""
    
    identificacion = input("Identificacion de la ruta: ")
    destino = input("Destino: ")
    horario = input("Horario (HH:MM): ")

    rutas.agregar(Ruta(identificacion, destino, horario))

    print("Ruta registrada correctamente.")


# Registrar un autobus
def registrar_autobus():
    
    """Registra un autobús solo si la ruta indicada ya existe."""
    
    identificacion = input("Identificacion del autobus: ")
    capacidad = int(input("Capacidad de pasajeros: "))
    ruta = input("Identificacion de la ruta: ")

    if buscar_ruta_id(ruta) is None:
        print("No existe esa ruta.")
        return

    autobuses.agregar(Autobus(identificacion, capacidad, ruta))

    print("Autobus registrado correctamente.")


# Registrar un conductor
def registrar_conductor():
    
    """Solicita los datos de un conductor y lo agrega a la lista circular."""
    
    identificacion = input("Identificacion del conductor: ")
    nombre = input("Nombre del conductor: ")

    conductores.agregar(Conductor(identificacion, nombre))

    print("Conductor registrado correctamente.")


# Registrar equipaje
def registrar_equipaje():
    
    """Solicita los datos de una maleta y la coloca en la pila de equipajes."""
    
    identificacion = input("Identificacion del equipaje: ")
    pasajero = input("Nombre del pasajero: ")
    equipajes.agregar(Equipaje(identificacion, pasajero))
    print("Equipaje registrado correctamente.")

# Atender al siguiente pasajero
def atender_pasajero():
    
    """Atiende al siguiente pasajero y registra su salida si hay ruta y autobús."""
    
    if pasajeros.is_empty():
        print("No hay pasajeros en espera.")
        return
    pasajero = pasajeros.atender()

    print("\nPasajero atendido:", pasajero.nombre)
    print("Destino:", pasajero.destino)

    ruta = buscar_ruta(pasajero.destino)
    if ruta is None:
        print("No hay una ruta para ese destino.")
        return
    print("Ruta asignada:", ruta.identificacion)

    autobus = buscar_autobus(ruta.identificacion)

    if autobus is None:
        print("No hay un autobus para esa ruta.")
        return

    print("Autobus asignado:", autobus.identificacion)

    conductor = conductores.siguiente_conductor()

    if conductor is not None:
        print("Conductor asignado:", conductor.nombre)

    salidas.agregar(Salida(autobus.identificacion,
        ruta.identificacion,
        ruta.horario))
    print("Salida registrada correctamente.")

# Retirar equipaje
def retirar_equipaje():
    
    """Retira de la pila la maleta agregada más recientemente."""
    
    if equipajes.is_empty():
        print("No hay equipajes.")
        return
    equipaje = equipajes.retirar()
    print("Equipaje retirado:", equipaje.identificacion)
    print("Pertenece a:", equipaje.pasajero)


# Asignar un autobus a un anden
def asignar_anden():
    
    """Valida un autobús y solicita la posición del andén donde se asignará."""
    
    identificacion = input("Identificacion del autobus: ")

    if buscar_autobus_por_id(identificacion) is None:
        print("No existe ese autobus.")
        return

    fila = int(input("Fila (0 a 2): "))
    columna = int(input("Columna (0 a 2): "))

    andenes.asignar(fila, columna, identificacion)


# Buscar autobus por identificacion
def buscar_autobus_por_id(identificacion):
    """Busca un autobús por su identificador y devuelve el objeto encontrado."""
    actual = autobuses.inicio
    while actual is not None:
        if actual.dato.identificacion == identificacion:
            return actual.dato
        actual = actual.siguiente
    return None

# Menu principal
def main():
    
    """Muestra el menú repetidamente y ejecuta la opción seleccionada."""
    
    while True:
        print("\n===== TERMINAL DE AUTOBUSES =====")
        print("1. Mostrar informacion")
        print("2. Registrar pasajero")
        print("3. Registrar ruta")
        print("4. Registrar autobus")
        print("5. Registrar conductor")
        print("6. Registrar equipaje")
        print("7. Atender pasajero")
        print("8. Retirar equipaje")
        print("9. Asignar autobus a un anden")
        print("10. Ordenar rutas por identificacion")
        print("11. Ordenar salidas por horario")
        print("0. Salir")
        try:
            opcion = int(input("\nSelecciona una opcion: "))
            if opcion == 1:
                mostrar_datos()
            elif opcion == 2:
                registrar_pasajero()
            elif opcion == 3:
                registrar_ruta()
            elif opcion == 4:
                registrar_autobus()
            elif opcion == 5:
                registrar_conductor()
            elif opcion == 6:
                registrar_equipaje()
            elif opcion == 7:
                atender_pasajero()
            elif opcion == 8:
                retirar_equipaje()
            elif opcion == 9:
                asignar_anden()
            elif opcion == 10:
                if rutas.inicio is None:
                    print("No hay rutas registradas.")
                else:
                    quicksort(rutas.inicio, rutas.fin)
                    print("Rutas ordenadas correctamente.")
                    rutas.mostrar_adelante()
            elif opcion == 11:
                if salidas.inicio is None:
                    print("No hay salidas registradas.")
                else:
                    ordenar_insercion(salidas.inicio)
                    print("Salidas ordenadas por horario.")
                    actual = salidas.inicio
                    while actual is not None:
                        print(actual.dato.autobus,
                            actual.dato.ruta,
                            actual.dato.horario)
                        actual = actual.siguiente
            elif opcion == 0:
                print("Gracias por utilizar el sistema.")
                break
            else:
                print("Opcion no valida.")

        except ValueError:
            print("Ingresa un dato valido.")

main()
