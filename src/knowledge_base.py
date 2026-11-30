
import json
from pathlib import Path


class KnowledgeBase:
    """
    Gestiona la base de conocimiento del sistema TransMiRoute AI.
    """

    def __init__(self):
        self.estaciones = {}
        self.grafo = {}

    def cargar_datos(self):
        """Carga las estaciones y conexiones desde el archivo JSON."""

        ruta_archivo = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "transmilenio.json"
        )

        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        self.estaciones = {
            estacion["id"]: estacion
            for estacion in datos["estaciones"]
        }

        self.grafo = {
            estacion_id: []
            for estacion_id in self.estaciones
        }

        for origen, destino, costo in datos["conexiones"]:
            if origen not in self.grafo or destino not in self.grafo:
                raise ValueError(
                    f"Conexion con estacion desconocida: {origen} - {destino}"
                )

            # Las conexiones se consideran bidireccionales.
            self.grafo[origen].append((destino, costo))
            self.grafo[destino].append((origen, costo))

        return self.grafo

    def obtener_nombre(self, estacion_id):
        """Devuelve el nombre de una estación."""

        if estacion_id not in self.estaciones:
            return None

        return self.estaciones[estacion_id]["nombre"]

    def listar_estaciones(self):
        """Muestra las estaciones disponibles."""

        return [
            estacion["nombre"]
            for estacion in self.estaciones.values()
        ]
