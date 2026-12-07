"""Algoritmos de ordenamiento para listas enlazadas de rutas y salidas."""


def dividir(inicio, fin):
    
    """Particiona una lista doble usando el identificador final como pivote."""
    
    pivote = fin.dato.identificacion
    i = inicio.anterior
    actual = inicio
    while actual != fin:
        if actual.dato.identificacion <= pivote:
            if i is None:
                i = inicio
            else:
                i = i.siguiente

            i.dato, actual.dato = actual.dato, i.dato

        actual = actual.siguiente

    if i is None:
        i = inicio
    else:
        i = i.siguiente

    i.dato, fin.dato = fin.dato, i.dato
    return i

def quicksort(inicio, fin):
    
    """Ordena por identificador los datos entre los nodos inicial y final."""
    
    if inicio is not None and fin is not None and inicio != fin and inicio != fin.siguiente:
        pivote = dividir(inicio, fin)
        quicksort(inicio, pivote.anterior)
        quicksort(pivote.siguiente, fin)

def ordenar_insercion(inicio):
    
    """Ordena por horario los datos de una lista doble mediante inserción."""
    
    actual = inicio.siguiente
    while actual is not None:
        dato = actual.dato
        anterior = actual.anterior

        while anterior is not None and anterior.dato.horario > dato.horario:
            anterior.siguiente.dato = anterior.dato
            anterior = anterior.anterior
        if anterior is None:
            inicio.dato = dato
        else:
            anterior.siguiente.dato = dato

        actual = actual.siguiente

