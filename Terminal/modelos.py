"""Modelos de datos que representan las entidades de la terminal."""


class Pasajero: 
    
    """Persona que espera atención, con identificador, nombre y destino."""

    def __init__(self, identificacion, nombre, destino):
        """Guarda la identificación, el nombre y el destino del pasajero."""
        self.identificacion = identificacion
        self.nombre = nombre
        self.destino = destino

class Ruta:
    
    """Trayecto ofrecido por la terminal, con destino y horario."""

    def __init__(self, identificacion, destino, horario):
        """Guarda el identificador, el destino y el horario de la ruta."""
        self.identificacion = identificacion
        self.destino = destino
        self.horario = horario

class Autobus:
    
    """Vehículo de la terminal con capacidad y ruta asociada."""

    def __init__(self, identificacion, capacidad, ruta):
        """Guarda el identificador, la capacidad y el identificador de ruta."""
        self.identificacion = identificacion
        self.capacidad = capacidad
        self.ruta = ruta

class Conductor:
    
    """Conductor identificado por un código y un nombre."""

    def __init__(self, identificacion, nombre):
        """Guarda la identificación y el nombre del conductor."""
        self.identificacion = identificacion
        self.nombre = nombre

class Equipaje:
    
    """Maleta identificada y vinculada al nombre de un pasajero."""

    def __init__(self, identificacion, pasajero):
        
        """Guarda la identificación del equipaje y el nombre de su pasajero."""
        
        self.identificacion = identificacion
        self.pasajero = pasajero

class Salida:
    
    """Registro de una salida con autobús, ruta y horario."""

    def __init__(self, autobus, ruta, horario):
        """Guarda los datos de autobús, ruta y horario de la salida."""
        self.autobus = autobus
        self.ruta = ruta
        self.horario = horario