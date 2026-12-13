
# Mapa conceptual – Aprendizaje supervisado en TransMiRoute-AI

El aprendizaje supervisado permite entrenar un modelo utilizando datos etiquetados para realizar predicciones o clasificaciones.

```mermaid
flowchart TD
    A["INTELIGENCIA ARTIFICIAL"] --> B["Aprendizaje supervisado"]
    B --> C["Dataset etiquetado"]
    B --> D["Modelo de clasificación"]
    B --> E["Evaluación"]

    C --> F["36 registros simulados"]
    F --> G["Variables de entrada"]
    G --> G1["Estaciones recorridas"]
    G --> G2["Transbordos"]
    G --> G3["Hora pico"]
    G --> G4["Tipo de día"]
    G --> G5["Nivel de demanda"]

    F --> H["Variable objetivo"]
    H --> I["Duración corta, media o larga"]

    D --> J["Árbol de decisión"]
    J --> K["Entrenamiento"]
    K --> L["75 % de los datos"]
    K --> M["25 % para pruebas"]

    E --> N["Métricas"]
    N --> O["Accuracy"]
    N --> P["Precisión, recall y F1-score"]
    N --> Q["Matriz de confusión"]

    A --> R["Proyecto TransMiRoute-AI"]
    R --> S["Búsqueda de rutas mediante Dijkstra y reglas"]
    R --> T["Clasificación supervisada de recorridos"]

    T --> U["Predicción de duración estimada"]
    U --> V["Limitación: datos simulados"]
```

## Relación con el proyecto

TransMiRoute-AI integra dos enfoques de inteligencia artificial:

- Búsqueda y reglas: permite encontrar recorridos entre estaciones.
- Aprendizaje supervisado: utiliza un árbol de decisión para clasificar los recorridos según su duración estimada.

El modelo fue entrenado con datos simulados de carácter académico, por lo que sus resultados no representan tiempos reales de operación del sistema de transporte.
