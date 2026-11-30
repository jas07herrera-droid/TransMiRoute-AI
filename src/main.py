
import sys
from pathlib import Path

# Permitir importar los modulos del proyecto
sys.path.insert(0, str(Path(__file__).resolve().parent))

from knowledge_base import KnowledgeBase
from rules import RouteRules
from search import RouteSearch


def mostrar_estaciones(kb):
    print("\nESTACIONES DISPONIBLES:")

    for estacion_id, estacion in kb.estaciones.items():
        print(f"- {estacion['nombre']} ({estacion_id})")


def ejecutar_sistema():
    print("=" * 45)
    print("             TRANSMIROUTE AI")
    print(" Sistema inteligente de busqueda de rutas")
    print("=" * 45)

    # Cargar la base de conocimiento
    kb = KnowledgeBase()
    kb.cargar_datos()

    # Inicializar las reglas y el algoritmo
    reglas = RouteRules(kb)
    buscador = RouteSearch(kb, reglas)

    mostrar_estaciones(kb)

    print("\n" + "-" * 45)

    origen = input("\nIngrese la estacion de origen: ").strip().lower()
    destino = input("Ingrese la estacion de destino: ").strip().lower()

    print("\nAnalizando conexiones y reglas logicas...")

    resultado = buscador.buscar_mejor_ruta(origen, destino)

    if resultado is None:
        print("\nNo se encontro una ruta disponible.")
        return

    print("\n" + "=" * 45)
    print("           MEJOR RUTA ENCONTRADA")
    print("=" * 45)

    for i, estacion_id in enumerate(resultado["ruta"]):
        nombre = kb.obtener_nombre(estacion_id)
        print(f"{i + 1}. {nombre}")

    print("\nRESULTADOS DEL SISTEMA")
    print("-" * 45)
    print(f"Origen: {kb.obtener_nombre(origen)}")
    print(f"Destino: {kb.obtener_nombre(destino)}")
    print(f"Estaciones recorridas: {len(resultado['ruta'])}")
    print(f"Costo total: {resultado['costo_total']} unidades")
    print(
        "Estaciones exploradas: "
        f"{resultado['estaciones_exploradas']}"
    )

    print("\nRuta calculada mediante busqueda de costo uniforme.")
    print("=" * 45)


if __name__ == "__main__":
    ejecutar_sistema()
