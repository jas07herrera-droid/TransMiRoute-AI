
import heapq


class RouteSearch:
    """
    Algoritmo de busqueda de costo uniforme (Dijkstra)
    para encontrar la ruta de menor costo.
    """

    def __init__(self, knowledge_base, rules):
        self.kb = knowledge_base
        self.rules = rules

    def buscar_mejor_ruta(self, origen, destino):
        """Encuentra la ruta de menor costo entre dos estaciones."""

        if not self.rules.estacion_existe(origen):
            return None

        if not self.rules.estacion_existe(destino):
            return None

        if origen == destino:
            return {
                "ruta": [origen],
                "costo_total": 0,
                "estaciones_exploradas": 1
            }

        # Cola de prioridad: costo, estacion, recorrido
        cola = [(0, origen, [origen])]

        # Menor costo conocido para cada estacion
        mejores_costos = {origen: 0}

        exploradas = 0

        while cola:
            costo_actual, estacion, ruta = heapq.heappop(cola)

            if costo_actual > mejores_costos.get(estacion, float("inf")):
                continue

            exploradas += 1

            # Si llegamos al destino, encontramos la mejor ruta
            if estacion == destino:
                return {
                    "ruta": ruta,
                    "costo_total": costo_actual,
                    "estaciones_exploradas": exploradas
                }

            # Evaluar las estaciones vecinas
            for vecino, costo in self.kb.grafo[estacion]:

                if not self.rules.puede_avanzar(estacion, vecino):
                    continue

                nuevo_costo = costo_actual + costo

                if nuevo_costo < mejores_costos.get(
                    vecino, float("inf")
                ):
                    mejores_costos[vecino] = nuevo_costo

                    nueva_ruta = ruta + [vecino]

                    heapq.heappush(
                        cola,
                        (nuevo_costo, vecino, nueva_ruta)
                    )

        # No existe una ruta disponible
        return None
