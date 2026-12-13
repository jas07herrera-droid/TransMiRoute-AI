

import sys
import unittest
from pathlib import Path

# Identifica la carpeta principal del proyecto.
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

# Importa el modelo desde la carpeta src.
from src.modelo_supervisado import (
    load_data,
    train_model,
    FEATURES,
    TARGET
)



class TestModeloSupervisado(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Carga los datos y entrena el modelo una sola vez."""
        cls.df = load_data()
        cls.model, cls.X_test, cls.y_test = train_model(cls.df)

    def test_carga_dataset(self):
        """Comprueba que se carguen los 36 registros."""
        self.assertEqual(len(self.df), 36)

    def test_columnas_requeridas(self):
        """Comprueba que existan las variables del modelo."""
        for column in FEATURES + [TARGET]:
            self.assertIn(column, self.df.columns)

    def test_variable_objetivo(self):
        """Comprueba que existan las tres categorías."""
        categorias = set(self.df[TARGET])
        self.assertEqual(categorias, {"corta", "media", "larga"})

    def test_entrenamiento_modelo(self):
        """Comprueba que el árbol de decisión esté entrenado."""
        self.assertIsNotNone(self.model)
        self.assertEqual(
            self.model.named_steps["clasificador"].__class__.__name__,
            "DecisionTreeClassifier"
        )

    def test_predicciones(self):
        """Comprueba que el modelo genere categorías válidas."""
        predicciones = self.model.predict(self.X_test)

        self.assertEqual(len(predicciones), len(self.y_test))

        for prediccion in predicciones:
            self.assertIn(
                prediccion,
                ["corta", "media", "larga"]
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)