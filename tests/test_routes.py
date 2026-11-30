
import unittest
import sys
from pathlib import Path

# Permitir importar los módulos del proyecto
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from knowledge_base import KnowledgeBase
from rules import RouteRules
from search import RouteSearch


class TestTransMiRoute(unittest.TestCase):

    def setUp(self):
        self.kb = KnowledgeBase()
        self.kb.cargar_datos()
        self.rules = RouteRules(self.kb)
        self.search = RouteSearch(self.kb, self.rules)

    def test_estacion_existente(self):
        self.assertTrue(
            self.rules.estacion_existe("portal_usme")
        )

    def test_estacion_inexistente(self):
        self.assertFalse(
            self.rules.estacion_existe("monserrate")
        )

    def test_conexion_directa(self):
        self.assertTrue(
            self.rules.existe_conexion("portal_usme", "molinos")
        )

    def test_conexion_inexistente(self):
        self.assertFalse(
            self.rules.existe_conexion("portal_usme", "consuelo")
        )

    def test_ruta_corta(self):
        resultado = self.search.buscar_mejor_ruta(
            "portal_usme", "socorro"
        )
        self.assertIsNotNone(resultado)
        self.assertEqual(
            resultado["ruta"],
            ["portal_usme", "molinos", "consuelo", "socorro"]
        )
        self.assertEqual(resultado["costo_total"], 6)

    def test_origen_igual_destino(self):
        resultado = self.search.buscar_mejor_ruta(
            "portal_usme", "portal_usme"
        )
        self.assertIsNotNone(resultado)
        self.assertEqual(
            resultado["ruta"], ["portal_usme"]
        )
        self.assertEqual(resultado["costo_total"], 0)


if __name__ == "__main__":
    unittest.main()
