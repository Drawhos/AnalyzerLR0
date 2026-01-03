import copy

from estado import Estado
from produccion import Produccion


class Automata:

    def __init__(self):
        self.estados = []
        self.nestado = 1

    def crear_automata(self, gramatica) -> None:
        self.crear_estado_inicial(gramatica)

    def expandir_gramatica(self, gramatica) -> Produccion:
        produccion_inicial = Produccion("S", gramatica.inicial, gramatica.no_terminales + gramatica.terminales)
        produccion_inicial.produccion_separadas.insert(0, ".")
        return produccion_inicial

    def caracter_siguiente(self, produccion_separadas):
        posicion_punto = produccion_separadas.index('.')
        try:
            caracter_siguiente = produccion_separadas[posicion_punto + 1]
        except IndexError:
            return posicion_punto, 'Fuera de rango'
        return posicion_punto, caracter_siguiente

    def intercambiar_posicion_punto(self, lista, i, j) -> None:
        lista[i], lista[j] = lista[j], lista[i]

    def producciones_no_terminales_en_estado(self, noTerminales, estado) -> None:
        no_terminales_replica = copy.deepcopy(noTerminales)
        for prod in estado.producciones:
            posicion_punto, caracter_siguiente = self.caracter_siguiente(prod.produccion_separadas)
            for noTerm in no_terminales_replica:
                if caracter_siguiente == noTerm:
                    no_terminales_replica.remove(noTerm)
                    for prodGram in self.estados[0].producciones:
                        if prodGram.simbolo == noTerm:
                            estado.producciones.append(prodGram)

    def verificar_si_estado_es_diferente(self, estado)-> str:
        check = False
        for estadoAlmacenado in self.estados:
            for i in range(0,len(estadoAlmacenado.producciones)):
                try:
                    prod_sep_1 = estadoAlmacenado.producciones[i].produccion_separadas
                    prod_sep_2 = estado.producciones[i].produccion_separadas
                except IndexError:
                    break
                else:
                    if prod_sep_1 == prod_sep_2:
                        check = True
                    else:
                        break
            if check:
                return estadoAlmacenado.nestado
        return 'Sin coincidencia'

    def avanzar_estado(self, estado, noTerminales):
        produccionesEstado = copy.deepcopy(estado.producciones)
        for i in range(0,len(estado.producciones)): 
            prod_que_avanza = estado.producciones[i]
            posicion_punto_principal, caracter_siguiente = self.caracter_siguiente(prod_que_avanza.produccion_separadas)
            if caracter_siguiente == 'Fuera de rango':
                continue
            nuevo_estado = Estado(str(self.nestado))
            self.nestado += 1
            for j in range(0,len(estado.producciones)): ###
                new_prod = copy.deepcopy(estado.producciones[j])
                posicion_punto, caracter_siguiente_prod = self.caracter_siguiente(new_prod.produccion_separadas)  
                if caracter_siguiente_prod == caracter_siguiente:
                    self.intercambiar_posicion_punto(new_prod.produccion_separadas, posicion_punto, posicion_punto + 1)
                    nuevo_estado.producciones.append(new_prod)           
            self.producciones_no_terminales_en_estado(noTerminales, nuevo_estado)
            isla_repetida = self.verificar_si_estado_es_diferente(nuevo_estado)
            if self.verificar_si_estado_es_diferente(nuevo_estado) != 'Sin coincidencia': 
                self.nestado -= 1
                if isla_repetida not in estado.va_a:
                    estado.va_a.append(isla_repetida)
                continue
            if nuevo_estado.nestado not in estado.va_a:
                estado.va_a.append(nuevo_estado.nestado)
            self.estados.append(nuevo_estado)
            self.avanzar_estado(nuevo_estado, noTerminales)

    def crear_estado_inicial(self, gramatica):
        nuevo_estado = Estado("0")
        nuevo_estado.producciones.append(self.expandir_gramatica(gramatica))
        for produccion in gramatica.producciones:
            produccion.produccion_separadas.insert(0, ".")
            nuevo_estado.producciones.append(produccion)
        self.estados.append(nuevo_estado)
        self.avanzar_estado(nuevo_estado, gramatica.no_terminales)

        for i in self.estados:
            print(i.nestado)
            for j in i.producciones:
                print(j.simbolo  + ' -> ' + ''.join(j.produccion_separadas))
            print('Conexiones: ' + str(i.va_a) + '\n')