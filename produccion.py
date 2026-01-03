import re


class Produccion:
    def __init__ (self, simbolo: str, produccion: str, simbolos):
        self.simbolo = simbolo
        self.produccion = produccion
        self.produccion_separadas = self.separar_palabra(produccion, simbolos)

    def __str__(self):
        return str(self.simbolo) + " -> " + str(self.produccion)

    def separar_palabra(self, palabra, delimitadores):
        # Crear un patrón de regex para encontrar los delimitadores en la palabra
        patron = '|'.join(map(re.escape, delimitadores))

        # Encontrar todas las coincidencias del patrón en la palabra
        coincidencias = re.findall(patron, palabra)

        # Verificar si la palabra original se puede reconstruir exactamente con las coincidencias
        reconstruida = ''.join(coincidencias)
        if reconstruida == palabra:
            return coincidencias
        else:
            return []
