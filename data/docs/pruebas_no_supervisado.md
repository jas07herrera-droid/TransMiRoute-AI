
# Pruebas del modelo no supervisado – TransMiRoute-AI

## 1. Objetivo

Comprobar el funcionamiento del modelo de aprendizaje no supervisado implementado mediante el algoritmo K-Means, verificando la carga de datos, la preparación de las variables, la identificación de grupos y la asignación de nuevos recorridos.

## 2. Entorno de ejecución

- Lenguaje: Python 3.13.5.
- Procesamiento de datos: Pandas.
- Aprendizaje automático: Scikit-learn.
- Algoritmo: K-Means.
- Dataset: recorridos_agrupamiento.csv.
- Registros analizados: 36.
- Variables utilizadas: 5.

## 3. Selección del número de grupos

Se compararon diferentes valores de K utilizando el coeficiente de silueta.

| Número de grupos (K) | Coeficiente de silueta |
|---|---:|
| 2 | 0,3175 |
| 3 | 0,3114 |
| 4 | 0,3445 |
| 5 | 0,3398 |

El mejor resultado se obtuvo con K = 4, alcanzando un coeficiente de silueta de 0,3445.

Por esta razón se seleccionaron cuatro grupos para el análisis de los recorridos.

## 4. Resultados de los agrupamientos

El modelo identificó los siguientes grupos:

| Grupo | Cantidad de viajes | Estaciones promedio | Transbordos promedio | Proporción en hora pico |
|---|---:|---:|---:|---:|
| 0 | 11 | 6,00 | 0,36 | 1,00 |
| 1 | 12 | 4,83 | 0,33 | 0,00 |
| 2 | 6 | 10,17 | 1,50 | 0,00 |
| 3 | 7 | 11,86 | 2,14 | 1,00 |

Los resultados permiten identificar cuatro perfiles:

- Grupo 0: recorridos de extensión intermedia, principalmente en hora pico.
- Grupo 1: recorridos con menor cantidad de estaciones y sin registros en hora pico.
- Grupo 2: recorridos con mayor cantidad de estaciones y transbordos, fuera de hora pico.
- Grupo 3: recorridos extensos, con más transbordos y realizados en hora pico.

Estas descripciones corresponden a los patrones encontrados en el dataset simulado.

## 5. Prueba de predicción de un nuevo recorrido

Se ingresó un recorrido con las siguientes características:

- Estaciones recorridas: 7.
- Transbordos: 1.
- Hora pico: 1.
- Tipo de día: hábil.
- Nivel de demanda: alta.

Resultado: el modelo asignó este recorrido al grupo 0.

Esto demuestra que el modelo puede utilizar los agrupamientos identificados para asignar nuevos registros a uno de los grupos existentes.

## 6. Análisis de los resultados

El coeficiente de silueta de 0,3445 fue el mayor entre los valores de K evaluados. Esto indica que la configuración de cuatro grupos presenta la mejor separación relativa dentro de las alternativas probadas.

Sin embargo, el resultado también muestra que existe similitud entre algunos recorridos de diferentes grupos, por lo que la separación no es completamente definida.

## 7. Limitaciones

Los datos utilizados son simulados con fines académicos y no representan registros oficiales de TransMilenio.

El coeficiente de silueta y los agrupamientos obtenidos describen únicamente la muestra utilizada. Para aplicar este modelo en un entorno real sería necesario contar con datos de movilidad más amplios y representativos.

## 8. Conclusión

Las pruebas permitieron comprobar el funcionamiento del modelo K-Means en TransMiRoute-AI. El algoritmo identificó cuatro grupos de recorridos a partir de sus características, sin utilizar categorías previamente definidas.

Esta implementación permitió aplicar el aprendizaje no supervisado al proyecto de transporte masivo y complementar las funcionalidades desarrolladas en las actividades anteriores.
