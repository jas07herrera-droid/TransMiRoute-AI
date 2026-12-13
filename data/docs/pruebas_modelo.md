
# Pruebas del modelo supervisado – TransMiRoute-AI

## 1. Objetivo

Comprobar el funcionamiento del modelo de aprendizaje supervisado desarrollado mediante un árbol de decisión, evaluando su capacidad para clasificar recorridos de transporte masivo en categorías de duración corta, media y larga.

## 2. Entorno de ejecución

- Lenguaje: Python 3.13.5.
- Procesamiento de datos: Pandas.
- Aprendizaje automático: Scikit-learn.
- Algoritmo: Árbol de decisión de clasificación.
- Dataset: recorridos_entrenamiento.csv.
- Cantidad de registros: 36.

## 3. Pruebas realizadas

### Prueba 1. Carga de datos

Se ejecutó el programa para comprobar la lectura del archivo CSV.

Resultado: exitoso.

Se cargaron 36 registros y se identificaron 7 variables.

### Prueba 2. Entrenamiento del modelo

Se entrenó un árbol de decisión utilizando el 75 % de los registros y se reservó el 25 % para pruebas.

Resultado: exitoso.

La división se realizó mediante estratificación para conservar la representación de las tres categorías.

### Prueba 3. Evaluación del modelo

Se utilizaron las métricas de exactitud, precisión, recall y F1-score.

Resultado:

- Accuracy: 88,89 %.
- F1-score de recorridos cortos: 1,00.
- F1-score de recorridos medios: 0,86.
- F1-score de recorridos largos: 0,80.

### Prueba 4. Matriz de confusión

La matriz obtenida fue:

| Categoría real | Corta | Media | Larga |
|---|---:|---:|---:|
| Corta | 3 | 0 | 0 |
| Media | 0 | 3 | 0 |
| Larga | 0 | 1 | 2 |

Se identificó una clasificación incorrecta: un recorrido largo fue clasificado como medio.

### Prueba 5. Predicción de un nuevo recorrido

Se ingresó un recorrido con las siguientes características:

- Estaciones recorridas: 7.
- Transbordos: 1.
- Hora pico: sí.
- Tipo de día: hábil.
- Nivel de demanda: alto.

Resultado: el modelo clasificó el recorrido como medio.

### Prueba 6. Extracción de reglas

Se visualizaron las reglas aprendidas por el árbol de decisión.

El modelo estableció divisiones principalmente por la cantidad de estaciones recorridas, utilizando umbrales de 5,5 y 9,5 estaciones.

Resultado: exitoso.

## 4. Análisis de resultados

El modelo logró una exactitud del 88,89 % sobre los nueve registros utilizados para prueba. Los resultados muestran que pudo identificar correctamente las categorías corta y media, aunque presentó una confusión en uno de los recorridos largos.

La predicción de ejemplo permitió comprobar que el modelo recibe las características de un recorrido y devuelve una categoría estimada.

## 5. Limitaciones

Los datos utilizados fueron simulados con fines académicos y no corresponden a registros oficiales de TransMilenio.

Además, el conjunto de prueba contiene solamente nueve observaciones, por lo que las métricas obtenidas no permiten asegurar un desempeño generalizable a recorridos reales.

Para futuras mejoras se propone utilizar datos reales de movilidad, ampliar el conjunto de entrenamiento y comparar diferentes configuraciones del modelo.

## 6. Conclusión

Las pruebas permitieron comprobar el funcionamiento del componente de aprendizaje supervisado de TransMiRoute-AI. El árbol de decisión pudo entrenarse, generar predicciones y mostrar las reglas utilizadas para clasificar los recorridos.

Esta funcionalidad complementa el sistema de búsqueda de rutas desarrollado anteriormente, incorporando un componente de clasificación mediante aprendizaje automático.
