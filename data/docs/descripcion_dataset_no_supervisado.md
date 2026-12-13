
# Descripción del dataset – Aprendizaje no supervisado

## 1. Nombre del archivo

recorridos_agrupamiento.csv

## 2. Descripción general

Para desarrollar el componente de aprendizaje no supervisado de TransMiRoute-AI construí un conjunto de datos simulado con información de recorridos del sistema de transporte masivo.

El dataset contiene 36 registros y 5 variables relacionadas con las características de los viajes. Su finalidad es identificar grupos de recorridos con características similares mediante el algoritmo K-Means.

Los datos son simulados con fines académicos y no corresponden a registros oficiales de TransMilenio.

## 3. Variables utilizadas

| Variable | Descripción | Tipo |
|---|---|---|
| estaciones_recorridas | Cantidad de estaciones del recorrido | Numérica |
| transbordos | Cantidad de cambios de ruta | Numérica |
| hora_pico | Indica si el viaje ocurre en hora pico: 1 sí, 0 no | Numérica |
| tipo_dia | Día hábil o fin de semana | Categórica |
| nivel_demanda | Demanda baja, media o alta | Categórica |

## 4. Preparación de los datos

Para el procesamiento se utilizaron Pandas y Scikit-learn.

Las variables numéricas fueron normalizadas mediante StandardScaler y las variables categóricas se transformaron utilizando OneHotEncoder.

No se definió una variable objetivo ni se proporcionaron categorías previamente asignadas, porque el propósito del aprendizaje no supervisado es encontrar agrupaciones a partir de las similitudes presentes en los datos.

## 5. Algoritmo seleccionado

Se utilizó K-Means, un algoritmo de agrupamiento que busca organizar los registros en grupos según sus características.

Para seleccionar la cantidad de grupos se compararon diferentes valores de K utilizando el coeficiente de silueta.

## 6. Consideraciones sobre los datos

El conjunto de datos fue construido para demostrar académicamente el funcionamiento del aprendizaje no supervisado.

Por tanto, los grupos identificados representan patrones dentro de la muestra simulada y no perfiles oficiales de usuarios o recorridos de TransMilenio.

El modelo tampoco estima tiempos reales de viaje ni sustituye el sistema de búsqueda de rutas desarrollado anteriormente.
