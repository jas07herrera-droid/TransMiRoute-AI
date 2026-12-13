
# Descripción del dataset – TransMiRoute-AI

## 1. Nombre del archivo

`recorridos_entrenamiento.csv`

## 2. Descripción general

El dataset fue diseñado para complementar el proyecto TransMiRoute-AI mediante un modelo de aprendizaje supervisado.

Contiene registros simulados de recorridos del sistema de transporte masivo. Cada registro representa un viaje con características como la cantidad de estaciones recorridas, los transbordos, el horario, el tipo de día y el nivel de demanda.

El propósito es entrenar un modelo de clasificación que permita estimar si un recorrido tiene una duración corta, media o larga.

**Nota:** Los datos son simulados con fines académicos. No corresponden a registros históricos ni a mediciones oficiales de TransMilenio.

## 3. Características del dataset

El archivo contiene 36 registros y 7 columnas.

| Variable | Tipo de dato | Descripción |
|---|---|---|
| estaciones_recorridas | Entero | Cantidad de estaciones del recorrido. |
| transbordos | Entero | Número de cambios de ruta. |
| hora_pico | Entero | Indica si el recorrido ocurre en hora pico: 1 sí, 0 no. |
| tipo_dia | Categórico | Indica si el viaje ocurre en día hábil o fin de semana. |
| nivel_demanda | Categórico | Nivel de demanda: baja, media o alta. |
| duracion_minutos | Entero | Duración simulada del recorrido en minutos. |
| duracion_categoria | Categórico | Categoría asignada al recorrido: corta, media o larga. |

## 4. Variable objetivo

La variable que se busca predecir es `duracion_categoria`.

Se establecieron tres categorías:

- Corta: recorridos de hasta 15 minutos.
- Media: recorridos entre 16 y 30 minutos.
- Larga: recorridos de más de 30 minutos.

## 5. Variables de entrada del modelo

Para entrenar el árbol de decisión se utilizarán las siguientes variables:

- estaciones_recorridas
- transbordos
- hora_pico
- tipo_dia
- nivel_demanda

La columna `duracion_minutos` se conserva como referencia para la descripción y construcción de los registros, pero no se utilizará como variable de entrada, porque está directamente relacionada con la categoría que se desea predecir.

## 6. Origen y construcción de los datos

Debido a que el proyecto inicial TransMiRoute-AI dispone de una base de conocimiento de estaciones y conexiones, pero no cuenta con registros históricos de duración de viajes, se construyó un conjunto de datos simulado.

Los registros se diseñaron considerando características posibles de los recorridos, como la cantidad de estaciones, los transbordos, el horario y la demanda.

## 7. Uso del dataset

Este conjunto de datos será utilizado para:

1. Preparar y procesar la información en Python.
2. Entrenar un modelo de aprendizaje supervisado.
3. Aplicar un algoritmo de árbol de decisión.
4. Clasificar los recorridos según su duración estimada.
5. Evaluar el desempeño del modelo mediante métricas de clasificación.

## 8. Limitaciones

Al tratarse de datos simulados, los resultados representan una demostración académica del funcionamiento del aprendizaje supervisado.

El modelo no debe interpretarse como un predictor de tiempos reales de TransMilenio. Para una aplicación operativa sería necesario utilizar datos reales, suficientes y representativos de los recorridos.
