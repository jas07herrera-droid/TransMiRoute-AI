
# TransMiRoute AI
### Sistema inteligente de búsqueda de rutas en TransMilenio

## 1. Descripción del proyecto

TransMiRoute AI es un sistema inteligente desarrollado en Python que permite encontrar la mejor ruta entre dos estaciones del sistema de transporte TransMilenio.

El programa utiliza una base de conocimiento representada mediante reglas lógicas y conexiones entre estaciones. Para encontrar el recorrido de menor costo implementa el algoritmo de búsqueda de costo uniforme (Dijkstra).

## 2. Objetivo

Desarrollar un sistema basado en conocimiento que permita consultar estaciones, validar conexiones y encontrar rutas de menor costo entre dos puntos del sistema de transporte.

## 3. Tecnologías utilizadas

- Python 3.
- Visual Studio Code.
- JSON para almacenar la base de conocimiento.
- Biblioteca heapq para gestionar la cola de prioridad.
- Unittest para realizar pruebas automáticas.
- Git para el control de versiones.

## 4. Estructura del proyecto

TransMiRoute-AI/

- data/
  - transmilenio.json
- src/
  - knowledge_base.py
  - main.py
  - rules.py
  - search.py
- tests/
  - test_routes.py
- README.md
- requirements.txt

## 5. Funcionamiento del sistema

El sistema funciona mediante los siguientes componentes:

1. Base de conocimiento: almacena las estaciones, sus nombres, troncales y conexiones.
2. Reglas lógicas: verifican la existencia de estaciones y conexiones, y validan los recorridos.
3. Algoritmo de búsqueda: utiliza búsqueda de costo uniforme para encontrar una ruta de menor costo.
4. Interfaz por consola: solicita las estaciones de origen y destino y presenta el recorrido encontrado.

## 6. Instalación y ejecución

Requisitos:
- Tener Python 3 instalado.
- Contar con Visual Studio Code.

Pasos:

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir una terminal en la carpeta principal.
4. Ejecutar el programa con:

```bash
py src/main.py
```

5. Ingresar el identificador de la estación de origen y destino cuando el programa lo solicite.

## 7. Ejemplo de ejecución

Origen: portal_usme

Destino: avenida_jimenez

El sistema calcula una ruta y presenta las estaciones que conforman el recorrido, el costo total y la cantidad de estaciones exploradas.

## 8. Pruebas realizadas

Se implementaron pruebas automáticas con unittest para verificar:

- Existencia de estaciones.
- Validación de estaciones inexistentes.
- Conexiones directas.
- Conexiones inexistentes.
- Búsqueda de rutas cortas.
- Recorridos donde el origen y el destino son iguales.

Resultado de ejecución:

6 pruebas ejecutadas correctamente.

## 9. Conclusión

El desarrollo de TransMiRoute AI permitió aplicar conceptos de inteligencia artificial relacionados con la representación del conocimiento, los sistemas basados en reglas y las estrategias de búsqueda.

Mediante Python se construyó un sistema capaz de validar conexiones y encontrar recorridos de menor costo dentro de una red de estaciones.
