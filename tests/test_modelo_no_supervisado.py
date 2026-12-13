
import sys
import unittest
from pathlib import Path
import math

# Identifica la carpeta principal del proyecto.
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from src.modelo_no_supervisado import (
    load_data,
    prepare_data,
    select_best_k,
    train_model,
    FEATURES
)


class TestModeloNoSupervisado(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Carga los datos y prepara el modelo para las pruebas."""

        cls.df = load_data()
        cls.preprocessor, cls.X = prepare_data(cls.df)
        cls.best_k, cls.scores = select_best_k(cls.X)
        cls.model, cls.labels, cls.score = train_model(
            cls.X, cls.best_k
        )

    def test_carga_dataset(self):
        """Comprueba la carga de los 36 registros."""

        self.assertEqual(len(self.df), 36)

    def test_variables_requeridas(self):
        """Verifica que existan las cinco variables."""

        for column in FEATURES:
            self.assertIn(column, self.df.columns)

    def test_preparacion_datos(self):
        """Comprueba que los datos hayan sido transformados."""

        self.assertEqual(self.X.shape[0], 36)
        self.assertGreater(self.X.shape[1], 0)

    def test_seleccion_numero_grupos(self):
        """Comprueba que K esté dentro del rango evaluado."""

        self.assertIn(self.best_k, [2, 3, 4, 5])
        self.assertTrue(math.isfinite(self.score))

    def test_entrenamiento_agrupamiento(self):
        """Comprueba que K-Means genere los grupos."""

        self.assertIsNotNone(self.model)
        self.assertEqual(len(self.labels), 36)
        self.assertEqual(
            len(set(self.labels)),
            self.best_k
        )

    def test_prediccion_nuevo_recorrido(self):
        """Comprueba la asignación de un nuevo recorrido."""

        import pandas as pd

        nuevo_recorrido = pd.DataFrame([
            {
                "estaciones_recorridas": 7,
                "transbordos": 1,
                "hora_pico": 1,
                "tipo_dia": "habil",
                "nivel_demanda": "alta"
            }
        ])

        X_nuevo = self.preprocessor.transform(nuevo_recorrido)
        prediccion = self.model.predict(X_nuevo)

        self.assertEqual(len(prediccion), 1)
        self.assertIn(prediccion[0], range(self.best_k))


if __name__ == "__main__":
    unittest.main(verbosity=2)
