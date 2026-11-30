
class RouteRules:
    """
    Reglas logicas para la seleccion de rutas
    en el sistema TransMiRoute AI.
    """

    def __init__(self, knowledge_base):
        self.kb = knowledge_base

    def estacion_existe(self, estacion_id):
        """Regla 1: verificar que la estacion exista."""
        return estacion_id in self.kb.estaciones

    def existe_conexion(self, origen, destino):
        """Regla 2: verificar si dos estaciones estan conectadas."""
        if origen not in self.kb.grafo:
            return False

        return any(
            vecino == destino
            for vecino, costo in self.kb.grafo[origen]
        )

    def puede_avanzar(self, origen, destino):
        """
        Regla 3: permitir avanzar si ambas estaciones
        existen y tienen una conexion directa.
        """
        return (
            self.estacion_existe(origen)
            and self.estacion_existe(destino)
            and self.existe_conexion(origen, destino)
        )

    def validar_recorrido(self, ruta):
        """
        Regla 4: validar que todas las estaciones
        de una ruta sean consecutivamente accesibles.
        """
        if not ruta:
            return False

        if not all(self.estacion_existe(e) for e in ruta):
            return False

        return all(
            self.existe_conexion(ruta[i], ruta[i + 1])
            for i in range(len(ruta) - 1)
        )

    def obtener_costo(self, origen, destino):
        """Regla 5: obtener el costo de una conexion."""
        if not self.puede_avanzar(origen, destino):
            return None

        for vecino, costo in self.kb.grafo[origen]:
            if vecino == destino:
                return costo

        return None
