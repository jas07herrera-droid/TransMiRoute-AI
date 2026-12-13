
from pathlib import Path

import pandas as pd

from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import silhouette_score


# --------------------------------------------------
# 1. CONFIGURACIÓN DEL PROYECTO
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT_DIR / "data" / "recorridos_agrupamiento.csv"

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


# --------------------------------------------------
# 2. CARGA Y VALIDACIÓN DE LOS DATOS
# --------------------------------------------------

def load_data():
    """Carga y valida el dataset de recorridos."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    missing = [
        column for column in FEATURES
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Faltan columnas requeridas: {missing}"
        )

    if df[FEATURES].isnull().any().any():
        raise ValueError(
            "El dataset contiene valores vacíos."
        )

    if len(df) < 3:
        raise ValueError(
            "Se necesitan al menos tres recorridos."
        )

    return df


# --------------------------------------------------
# 3. PREPARACIÓN Y NORMALIZACIÓN
# --------------------------------------------------

def prepare_data(df):
    """Codifica variables categóricas y escala las numéricas."""

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numericas",
                StandardScaler(),
                NUMERIC_FEATURES
            ),
            (
                "categoricas",
                OneHotEncoder(handle_unknown="ignore"),
                CATEGORICAL_FEATURES
            )
        ],
        remainder="drop"
    )

    X = preprocessor.fit_transform(df[FEATURES])

    return preprocessor, X


# --------------------------------------------------
# 4. SELECCIÓN DEL NÚMERO DE GRUPOS
# --------------------------------------------------

def select_best_k(X):
    """Compara distintos valores de K mediante silueta."""

    scores = {}

    max_k = min(5, len(X) - 1)

    for k in range(2, max_k + 1):

        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        labels = model.fit_predict(X)

        score = silhouette_score(X, labels)

        scores[k] = score

        print(
            f"K = {k} | Coeficiente de silueta: {score:.4f}"
        )

    best_k = max(scores, key=scores.get)

    return best_k, scores


# --------------------------------------------------
# 5. ENTRENAMIENTO DEL MODELO
# --------------------------------------------------

def train_model(X, best_k):
    """Entrena K-Means con el número de grupos seleccionado."""

    model = KMeans(
        n_clusters=best_k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    score = silhouette_score(X, labels)

    return model, labels, score


# --------------------------------------------------
# 6. INTERPRETACIÓN DE LOS AGRUPAMIENTOS
# --------------------------------------------------

def describe_clusters(df, labels):
    """Muestra las características de cada grupo."""

    results = df.copy()
    results["cluster"] = labels

    print("\n========== TAMAÑO DE LOS GRUPOS ==========")

    print(
        results["cluster"]
        .value_counts()
        .sort_index()
    )

    print("\n========== PERFIL DE LOS GRUPOS ==========")

    profile = results.groupby("cluster").agg(
        cantidad_viajes=("cluster", "size"),
        estaciones_promedio=(
            "estaciones_recorridas", "mean"
        ),
        transbordos_promedio=("transbordos", "mean"),
        proporcion_hora_pico=("hora_pico", "mean")
    ).round(2)

    print(profile)

    print("\nDemanda por grupo:")
    print(
        pd.crosstab(
            results["cluster"],
            results["nivel_demanda"]
        )
    )

    print("\nTipo de día por grupo:")
    print(
        pd.crosstab(
            results["cluster"],
            results["tipo_dia"]
        )
    )


# --------------------------------------------------
# 7. PREDICCIÓN DE UN NUEVO RECORRIDO
# --------------------------------------------------

def predict_route(preprocessor, model):
    """Asigna un nuevo recorrido a uno de los grupos."""

    new_route = pd.DataFrame([
        {
            "estaciones_recorridas": 7,
            "transbordos": 1,
            "hora_pico": 1,
            "tipo_dia": "habil",
            "nivel_demanda": "alta"
        }
    ])

    X_new = preprocessor.transform(new_route[FEATURES])

    cluster = model.predict(X_new)

    print("\n========== NUEVO RECORRIDO ==========")
    print(new_route.to_string(index=False))
    print(f"\nGrupo asignado: {cluster[0]}")


# --------------------------------------------------
# 8. EJECUCIÓN PRINCIPAL
# --------------------------------------------------

def main():

    print("TRANSMIROUTE-AI - APRENDIZAJE NO SUPERVISADO")
    print("---------------------------------------------")

    df = load_data()

    print(f"\nRegistros cargados: {len(df)}")
    print(f"Variables utilizadas: {len(FEATURES)}")

    preprocessor, X = prepare_data(df)

    print("\n========== SELECCIÓN DE K ==========")

    best_k, scores = select_best_k(X)

    print(f"\nMejor cantidad de grupos: {best_k}")

    model, labels, score = train_model(X, best_k)

    print(
        f"Coeficiente de silueta final: {score:.4f}"
    )

    describe_clusters(df, labels)

    predict_route(preprocessor, model)


if __name__ == "__main__":
    main()
