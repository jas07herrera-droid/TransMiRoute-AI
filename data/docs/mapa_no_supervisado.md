
# Mapa conceptual – Aprendizaje no supervisado en TransMiRoute-AI

## Concepto general

El aprendizaje no supervisado permite identificar patrones y agrupaciones en conjuntos de datos sin utilizar categorías previamente definidas.

```mermaid
flowchart TD
    A["INTELIGENCIA ARTIFICIAL"] --> B["Aprendizaje no supervisado"]
    B --> C["Datos sin etiquetas"]
    B --> D["Técnicas de agrupamiento"]
    D --> E["Algoritmo K-Means"]

    C --> F["Dataset de recorridos"]
    F --> G["36 registros simulados"]
    G --> H["5 variables"]

    H --> H1["Estaciones recorridas"]
    H --> H2["Transbordos"]
    H --> H3["Hora pico"]
    H --> H4["Tipo de día"]
    H --> H5["Nivel de demanda"]

    E --> I["Preparación de datos"]
    I --> J["One Hot Encoding"]
    I --> K["Normalización"]
    J --> L["Agrupamiento"]
    K --> L

    L --> M["Selección de K"]
    M --> N["Coeficiente de silueta"]
    N --> O["4 grupos identificados"]

    O --> P["Interpretación de perfiles"]
    P --> Q["Asignación de nuevos recorridos"]

    A --> R["TransMiRoute-AI"]
    R --> S["Búsqueda de rutas y reglas"]
    R --> T["Clasificación supervisada"]
    R --> U["Agrupamiento no supervisado"]
```

## Aplicación en TransMiRoute-AI

El componente de aprendizaje no supervisado complementa el sistema de búsqueda de rutas mediante la identificación de grupos de recorridos con características similares.

Se utilizó K-Means para analizar 36 registros simulados, seleccionando cuatro grupos mediante la comparación del coeficiente de silueta.

El resultado permite identificar diferentes perfiles de recorridos según la cantidad de estaciones, los transbordos, el horario y el nivel de demanda.

Los grupos encontrados corresponden exclusivamente a los patrones del conjunto de datos simulado.
