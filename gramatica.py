from produccion import Produccion

class Gramatica:

    def __init__(self, terminales, no_terminales, producciones, inicial):
        self.terminales = terminales
        self.no_terminales = no_terminales
        self.producciones = producciones
        self.inicial = inicial