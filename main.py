import json

from automata import Automata
from gramatica import Gramatica
from produccion import Produccion

def crear_gramatica(datos):
    producciones = []
    nuevas_producciones = []

    for produccion in datos['producciones']:
        newProd = Produccion(produccion['simbolo'], produccion['produce'], datos['terminales'] + datos['noTerminales'])
        producciones.append(newProd)
        
    gramatica = Gramatica(datos['terminales'], datos['noTerminales'], producciones, datos['inicial'])
    return gramatica

respuesta = 's'
while respuesta == 's' or respuesta == 'S': 
    try:
        ruta = input("Por favor, ingresa la ruta del archivo JSON: ")
        with open(ruta) as archivo:
            datos = json.load(archivo)
        gramatica = crear_gramatica(datos)
    except FileNotFoundError:
        print("El archivo no se encontró. Por favor, verifica la ruta e inténtalo de nuevo.")
        continue
    except json.JSONDecodeError:
        print("El archivo no es un JSON válido. Por favor, verifica la ruta e inténtalo de nuevo.")
        continue

    automata = Automata()
    automata.crear_automata(gramatica)


    print("¿Deseas ingresar otra gramática? (s/n)")
    respuesta = input()
