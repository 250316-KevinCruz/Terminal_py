"""Definiciones de nodos para construir las listas y estructuras enlazadas."""


class NodoSimple:
    """Nodo con un dato y un enlace al siguiente nodo."""

    def __init__(self, dato):
        """Guarda el dato y deja el enlace siguiente inicialmente vacío."""
        self.dato = dato
        self.siguiente = None

class NodoDoble:
    """Nodo con un dato y enlaces al nodo anterior y al siguiente."""

    def __init__(self, dato):
        """Guarda el dato y deja ambos enlaces inicialmente vacíos."""
        self.dato = dato
        self.siguiente = None
        self.anterior = None