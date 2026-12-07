"""Estructuras de datos usadas para administrar la terminal de autobuses."""

from nodos import NodoSimple, NodoDoble


class MatrizAndenes:
    """Representa los andenes como una matriz fija de 3 filas por 3 columnas."""

    def __init__(self):
        
        """Crea la matriz y deja todos los andenes inicialmente libres."""
        
        self.filas = 3
        self.columnas = 3

        self.matriz = [[None for columna in range(self.columnas)]
        for fila in range(self.filas)] #este metodo crea nuestra matriz de 3 por 3 y cada posicion comienza en None porque aun no se a asignado ningun autobus

    def mostrar(self):
        
        """Imprime cada anden y señala si está libre o tiene un autobús."""
        
        print("\n--- ANDENES DE LA TERMINAL ---")

        for fila in range(self.filas):
            for columna in range(self.columnas):

                if self.matriz[fila][columna] is None:  #comprueba si el espacio esta vacio, sitiene none muestra libre
                    print("[Libre]", end=" ")
                else:
                    print(f"[{self.matriz[fila][columna]}]", end=" ") #si tiene un autobus mostrara su identificador(La f permite mostrar el contenido de la posició indicada por fila y columna.)

            print() #este print pasara a la siguiente linea al terminar una fila

    def asignar(self, fila, columna, autobus):
        
        """Asigna un autobús a una posición válida que esté desocupada."""
        
        if fila < 0 or fila >= self.filas: # Comprueba que la fila esté dentro de la matriz.
            print("Fila no valida.")
            return

        if columna < 0 or columna >= self.columnas: # Comprueba que la columna esté dentro de la matriz.
            print("Columna no valida.")
            return

        if self.matriz[fila][columna] is not None: #comprueba que no este vacio
            print("El anden ya esta ocupado.")
            return

        self.matriz[fila][columna] = autobus #accede a una posicion de la matriz
        print("Autobus asignado correctamente.")

    def liberar(self, fila, columna):
        
        """Deja libre un andén ocupado, si las coordenadas son válidas."""
        
        if fila < 0 or fila >= self.filas:
            print("Fila no valida.")
            return

        if columna < 0 or columna >= self.columnas:
            print("Columna no valida.")
            return

        if self.matriz[fila][columna] is None:
            print("El anden ya esta libre.")
            return

        self.matriz[fila][columna] = None
        print("Anden liberado correctamente.")

class ListaSimple:
    
    """Lista enlazada en una dirección, utilizada para almacenar autobuses."""
    

    def __init__(self):
        
        """Inicializa la lista sin elementos."""
        
        self.inicio = None #indica donde comienza la lista

    def agregar(self, dato):
        
        """Agrega un elemento al final de la lista."""
        
        nuevo = NodoSimple(dato) # Crea un nuevo nodo con el dato recibido.
        if self.inicio is None: # Si la lista está vacía, el nuevo nodo será el primero.
            self.inicio = nuevo
        else:
            # Comienza a recorrer la lista desde el inicio.
            actual = self.inicio
            # Avanza hasta encontrar el último nodo.
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo  # Conecta el último nodo con el nuevo.

    def agregar_inicio(self, dato):  # Agrega un elemento al principio de la lista.
        
        """Agrega un elemento antes del actual primer nodo."""
        
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.inicio
        self.inicio = nuevo

    def mostrar(self):
        
        """Imprime la identificación, capacidad y ruta de cada autobús."""
        
        actual = self.inicio # Comienza desde el primer nodo.
        while actual is not None: # Recorre la lista hasta llegar al final.
            print(actual.dato.identificacion, actual.dato.capacidad, actual.dato.ruta)
            actual = actual.siguiente

    def buscar(self, dato):
        
        """Devuelve True si encuentra el dato; de lo contrario, devuelve False."""
        
        actual = self.inicio
        while actual is not None: # Revisa cada nodo de la lista.
            if actual.dato == dato: # Comprueba si el dato coincide.
                return True
            
            actual = actual.siguiente # Avanza al siguiente nodo.
        return False  # Si termina el recorrido, no encontró el dato.

class ListaDoble:
    """Lista enlazada que permite recorrer sus elementos en ambos sentidos."""
    

    def __init__(self):
        
        """Inicializa los extremos de la lista vacía."""
        
        self.inicio = None # La lista comienza vacía.
        self.fin = None

    def agregar(self, dato):
        
        """Agrega un elemento al final y actualiza los enlaces de ambos sentidos."""
        
        nuevo = NodoDoble(dato)
        if self.inicio is None: # Si la lista está vacía, será el primero y el último.
            self.inicio = nuevo
            self.fin = nuevo
        else:
            self.fin.siguiente = nuevo  # El nuevo nodo se conecta después del último.
            nuevo.anterior = self.fin  # El nuevo nodo guarda quién es su anterior.
            self.fin = nuevo   # Actualiza el último nodo.

    def mostrar_adelante(self):
        """Imprime las rutas desde el primer nodo hasta el último."""
        actual = self.inicio # Comienza desde el primer nodo.
        while actual is not None: # Recorre la lista hacia adelante.
            print(actual.dato.identificacion, actual.dato.destino, actual.dato.horario)
            actual = actual.siguiente

    def mostrar_atras(self):
        """Imprime los elementos desde el último nodo hasta el primero."""
        actual = self.fin   # Comienza desde el último nodo.
        while actual is not None:  # Recorre la lista hacia atrás.
            print(actual.dato)
            actual = actual.anterior

    def eliminar(self, dato):
        """Elimina la primera coincidencia y conserva los enlaces de la lista."""
        if self.inicio is None:
            print("La lista esta vacia.")
            return

        actual = self.inicio # Comienza desde el primer nodo.
        while actual is not None: # Busca la ruta que queremos eliminar.
            if actual.dato == dato:
                if actual.anterior is None:  # Si es el primer nodo, cambia el inicio.
                    self.inicio = actual.siguiente
                else:
                    actual.anterior.siguiente = actual.siguiente

                if actual.siguiente is None:  # Si es el último nodo, cambia el final.
                    self.fin = actual.anterior
                else:
                    actual.siguiente.anterior = actual.anterior
                print("Ruta eliminada correctamente.")
                return

            actual = actual.siguiente   # Avanza al siguiente nodo.
        print("Ruta no encontrada.")

class ListaCircular:
    """Lista circular usada para asignar conductores por turnos."""

    def __init__(self):
        """Crea una lista vacía y un cursor sin conductor actual."""
        self.inicio = None
        self.actual = None

    def agregar(self, dato):
        """Agrega un elemento y conecta el último nodo de vuelta al primero."""
        nuevo = NodoSimple(dato)
        if self.inicio is None:
            self.inicio = nuevo
            nuevo.siguiente = nuevo
            self.actual = nuevo
        else:
            actual = self.inicio

            while actual.siguiente != self.inicio:
                actual = actual.siguiente

            actual.siguiente = nuevo
            nuevo.siguiente = self.inicio #Es la que permite que el último conductor vuelva al primero, formando un círculo.

    def mostrar(self):
        """Imprime cada conductor una vez, aunque los nodos formen un círculo."""
        if self.inicio is None:
            print("No hay conductores.")
            return
        actual = self.inicio
        while True:
            print(actual.dato.identificacion, actual.dato.nombre)
            actual = actual.siguiente
            if actual == self.inicio:
                break

    def siguiente_conductor(self):
        """Devuelve el conductor actual y avanza el turno al siguiente."""
        if self.actual is None:
            print("No hay conductores.")
            return None

        conductor = self.actual.dato
        self.actual = self.actual.siguiente
        return conductor
    

class Cola:
    """Cola FIFO para atender pasajeros en el orden en que llegan."""

    def __init__(self):
        """Inicializa la cola sin pasajeros."""
        self.frente = None
        self.final = None

    def agregar(self, dato): #coloca un pasajero al final de la fila.
        """Agrega un pasajero al final de la cola."""
        nuevo = NodoSimple(dato)
        if self.frente is None:
            self.frente = nuevo #señala al primer pasajero.
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo #eñala al último pasajero.

    def atender(self): #retira al primer pasajero para abordar.
        """Retira y devuelve al primer pasajero; si está vacía, devuelve None."""
        if self.frente is None:
            print("No hay pasajeros.")
            return
        pasajero = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return pasajero

    def peek(self): #muestra al primer pasajero sin sacarlo.
        """Devuelve el primer pasajero sin retirarlo, o None si no hay."""
        if self.frente is None:
            return None
        return self.frente.dato

    def is_empty(self): #devuelve True si no hay pasajeros y False si todavía hay alguien.
        """Indica si la cola no contiene pasajeros."""
        return self.frente is None


class Pila:
    """Pila LIFO para gestionar el equipaje que se retira primero por arriba."""

    def __init__(self):
        """Inicializa la pila sin equipaje."""
        self.tope = None

    def agregar(self, dato): #coloca una maleta encima de la pila.
        """Coloca un elemento nuevo en la parte superior de la pila."""
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    def retirar(self): #quita la maleta que está hasta arriba.
        """Retira y devuelve el elemento superior, o devuelve None si está vacía."""
        if self.tope is None:
            print("No hay equipaje.")
            return

        equipaje = self.tope.dato
        self.tope = self.tope.siguiente
        return equipaje

    def peek(self): #permite consultar qué maleta está arriba sin retirarla.
        """Devuelve el elemento superior sin retirarlo, o None si no hay."""
        if self.tope is None:
            return None

        return self.tope.dato

    def is_empty(self): #comprueba si la pila está vacía.s
        """Indica si la pila no contiene equipaje."""
        return self.tope is None



