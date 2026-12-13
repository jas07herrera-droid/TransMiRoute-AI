
from pathlib import Path

import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# --------------------------------------------------
# 1. CONFIGURACIÓN DEL PROYECTO
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT_DIR / "data" / "recorridos_entrenamiento.csv"

TARGET = "duracion_categoria"

NUMERIC_FEATURES = [
    "estaciones_recorridas",
    "transbordos",
    "hora_pico"
]

CATEGORICAL_FEATURES = [
    "tipo_dia",
    "nivel_demanda"
]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES

CLASSES = ["corta", "media", "larga"]


# --------------------------------------------------
# 2. CARGA Y VALIDACIÓN DE LOS DATOS
# --------------------------------------------------

def load_data():
    """Carga el dataset y verifica sus columnas."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró el dataset: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    required_columns = FEATURES + [TARGET]
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Faltan columnas en el dataset: {missing_columns}"
        )

    if df[required_columns].isnull().any().any():
        raise ValueError(
            "El dataset contiene valores vacíos."
        )

    return df


# --------------------------------------------------
# 3. PREPARACIÓN DE LOS DATOS
# --------------------------------------------------

def train_model(df):
    """Entrena un árbol de decisión de clasificación."""

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Codificación de las variables categóricas.
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categoricas",
                OneHotEncoder(handle_unknown="ignore"),
                CATEGORICAL_FEATURES
            )
        ],
        remainder="passthrough"
    )

    # Modelo de árbol de decisión.
    model = Pipeline(
        steps=[
            ("preprocesamiento", preprocessor),
            (
                "clasificador",
                DecisionTreeClassifier(
                    max_depth=3,
                    random_state=42
                )
            )
        ]
    )

    model.fit(X_train, y_train)

    return model, X_test, y_test


# --------------------------------------------------
# 4. EVALUACIÓN DEL MODELO
# --------------------------------------------------

def evaluate_model(model, X_test, y_test):
    """Calcula las métricas de evaluación."""

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n========== EVALUACIÓN DEL MODELO ==========")

    print(f"\nExactitud (accuracy): {accuracy:.2%}")

    print("\nReporte de clasificación:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=CLASSES,
            zero_division=0
        )
    )

    print("Matriz de confusión:")
    print(
        confusion_matrix(
            y_test,
            predictions,
            labels=CLASSES
        )
    )


# --------------------------------------------------
# 5. PREDICCIÓN DE UN NUEVO RECORRIDO
# --------------------------------------------------

def predict_route(model):
    """Clasifica un recorrido de ejemplo."""

    new_route = pd.DataFrame([
        {
            "estaciones_recorridas": 7,
            "transbordos": 1,
            "hora_pico": 1,
            "tipo_dia": "habil",
            "nivel_demanda": "alta"
        }
    ])

    prediction = model.predict(new_route)

    print("\n========== NUEVA PREDICCIÓN ==========")
    print(f"Características del recorrido:\n{new_route}")
    print(f"\nDuración estimada: {prediction[0]}")


# --------------------------------------------------
# 6. MOSTRAR LAS REGLAS DEL ÁRBOL
# --------------------------------------------------

def show_decision_rules(model):
    """Muestra las reglas aprendidas por el árbol."""

    preprocessor = model.named_steps["preprocesamiento"]
    classifier = model.named_steps["clasificador"]

    feature_names = preprocessor.get_feature_names_out()

    print("\n========== REGLAS DEL ÁRBOL ==========")

    print(
        export_text(
            classifier,
            feature_names=list(feature_names)
        )
    )


# --------------------------------------------------
# 7. EJECUCIÓN PRINCIPAL
# --------------------------------------------------

def main():
    print("TRANS MI ROUTE - MODELO SUPERVISADO")
    print("------------------------------------")

    df = load_data()

    print(f"\nRegistros cargados: {len(df)}")
    print(f"Variables disponibles: {len(df.columns)}")

    model, X_test, y_test = train_model(df)

    evaluate_model(model, X_test, y_test)

    predict_route(model)

    show_decision_rules(model)


if __name__ == "__main__":
    main()
