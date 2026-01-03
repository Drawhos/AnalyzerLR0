# Analizador LR(0)

Un analizador sintáctico **LR(0)** implementado en Python que construye automáticamente un autómata de estados finitos a partir de una gramática libre de contexto definida en formato JSON.

## 📋 Descripción

Este proyecto implementa un **analizador LR(0)**, uno de los analizadores sintácticos ascendentes más simples. El analizador:

1. **Lee una gramática** desde un archivo JSON
2. **Expande la gramática** agregando una producción inicial
3. **Construye un autómata de estados finitos** que reconoce los elementos LR(0)
4. **Genera los estados** que representan las transiciones y reducciones necesarias para analizar cadenas

## 🏗️ Estructura del Proyecto

```
├── main.py              # Punto de entrada del programa
├── automata.py          # Lógica del autómata LR(0)
├── gramatica.py         # Representación de la gramática
├── produccion.py        # Representación de las producciones
├── estado.py            # Representación de los estados del autómata
├── gramatica.json       # Ejemplo de gramática simple
└── gramatica2.json      # Ejemplo de gramática de expresiones aritméticas
```

## 📁 Módulos

### `main.py`
- **Función**: Punto de entrada del programa
- **Responsabilidades**:
  - Solicita la ruta de un archivo JSON al usuario
  - Carga y valida el archivo de gramática
  - Crea la instancia de `Gramatica`
  - Inicializa el `Automata` y genera los estados LR(0)
  - Permite procesar múltiples gramáticas en la misma sesión

### `automata.py`
- **Clase**: `Automata`
- **Responsabilidades**:
  - Implementa la construcción del autómata LR(0)
  - **`crear_automata(gramatica)`**: Inicia la construcción del autómata
  - **`expandir_gramatica(gramatica)`**: Agrega una producción inicial S → símbolo_inicial
  - **`crear_estado_inicial(gramatica)`**: Crea el estado inicial (estado 0) con las producciones iniciales
  - **`avanzar_estado(estado, noTerminales)`**: Construye los nuevos estados mediante transiciones
  - **`producciones_no_terminales_en_estado()`**: Expande las producciones para no terminales (clausura)
  - **`verificar_si_estado_es_diferente()`**: Detecta duplicados para evitar estados repetidos

### `gramatica.py`
- **Clase**: `Gramatica`
- **Atributos**:
  - `terminales`: Símbolos terminales de la gramática
  - `no_terminales`: Símbolos no terminales de la gramática
  - `producciones`: Lista de producciones
  - `inicial`: Símbolo inicial de la gramática

### `produccion.py`
- **Clase**: `Produccion`
- **Atributos**:
  - `simbolo`: El no terminal de la izquierda (ej: "A")
  - `produccion`: La cadena de derivación (ej: "aAbB")
  - `produccion_separadas`: Lista de símbolos separados (ej: ["a", "A", "b", "B"])
- **Métodos**:
  - **`separar_palabra()`**: Utiliza expresiones regulares para separar la producción en sus símbolos componentes

### `estado.py`
- **Clase**: `Estado`
- **Atributos**:
  - `nestado`: Identificador único del estado
  - `producciones`: Lista de elementos LR(0) (producciones con punto)
  - `va_a`: Estados a los que se transiciona desde este estado
  - `aceptado`: Indica si es un estado de aceptación

## 📝 Formato de Entrada (JSON)

La gramática debe definirse en un archivo JSON con la siguiente estructura:

```json
{
    "terminales": ["símbolo1", "símbolo2", ...],
    "noTerminales": ["A", "B", "C", ...],
    "inicial": "SímboloInicial",
    "producciones": [
        {
            "simbolo": "A",
            "produce": "producción1"
        },
        {
            "simbolo": "A",
            "produce": "producción2"
        },
        ...
    ]
}
```

### Ejemplo 1: Gramática Simple
```json
{
    "terminales": ["a", "b", "x", "y"],
    "noTerminales": ["A", "B"],
    "inicial": "A",
    "producciones": [
        {"simbolo": "A", "produce": "aA"},
        {"simbolo": "A", "produce": "x"},
        {"simbolo": "B", "produce": "bB"},
        {"simbolo": "B", "produce": "y"}
    ]
}
```

### Ejemplo 2: Gramática de Expresiones Aritméticas
```json
{
    "terminales": ["+", "*", "id", "(", ")"],
    "noTerminales": ["E", "T", "F"],
    "inicial": "E",
    "producciones": [
        {"simbolo": "E", "produce": "E+T"},
        {"simbolo": "E", "produce": "T"},
        {"simbolo": "T", "produce": "T*F"},
        {"simbolo": "T", "produce": "F"},
        {"simbolo": "F", "produce": "id"},
        {"simbolo": "F", "produce": "(E)"}
    ]
}
```

## 🚀 Cómo Usar

1. **Ejecutar el programa**:
   ```bash
   python main.py
   ```

2. **Ingresar la ruta del archivo JSON**:
   - El programa solicitará la ruta del archivo JSON que contiene la gramática
   - Ejemplo: `gramatica.json` o `C:\ruta\completa\gramatica.json`

3. **Ver la salida**:
   - El programa imprimirá los estados del autómata LR(0) generados
   - Cada estado muestra sus producciones con la posición del punto (•)

4. **Procesar otra gramática** (opcional):
   - Al finalizar, el programa pregunta si deseas ingresar otra gramática
   - Responde `s` (sí) o `n` (no)

## 📤 Salida

El programa genera y muestra los estados del autómata LR(0):

```
i - 0
S -> • A
A -> • aA
A -> • x
B -> • bB
B -> • y

i - 1
S -> A •

i - 2
A -> a • A
A -> • aA
A -> • x
...
```

Donde:
- `i - N` es el identificador del estado
- `•` (punto) marca la posición actual en la producción
- Las líneas representan elementos LR(0)

## 🔄 Algoritmo LR(0)

El algoritmo implementado sigue estos pasos:

1. **Expansión de la gramática**: Agrega S → símbolo_inicial
2. **Creación del estado inicial**: Contiene la producción S → •símbolo_inicial más todas las producciones iniciales
3. **Cálculo de clausura**: Expande las producciones para no terminales consecutivos al punto
4. **Transiciones**: Para cada símbolo (terminal o no terminal), crea un nuevo estado moviendo el punto
5. **Detección de duplicados**: Evita crear estados redundantes

## 🛠️ Requisitos

- Python 3.x
- No tiene dependencias externas
