
from app.services.building_graph_service import (
    build_building_graph
)

from app.services.route_service import (
    calculate_route
)


# Construir el grafo
graph = build_building_graph()


# Prueba 1: recorrido horizontal
print("\nPRUEBA 1: F piso 1 -> E piso 1")

route_1 = calculate_route(
    graph,
    "PAV_F_01",
    "PAV_E_01"
)

print("Recorrido:", route_1["path"])
print("Costo:", route_1["total_cost"])


# Prueba 2: recorrido usando ascensor
print("\nPRUEBA 2: F piso 1 -> E piso 2")

route_2 = calculate_route(
    graph,
    "PAV_F_01",
    "PAV_E_02"
)

print("Recorrido:", route_2["path"])
print("Costo:", route_2["total_cost"])

print("\nConexiones utilizadas:")

for step in route_2["steps"]:
    print(
        step["from"],
        "->",
        step["to"],
        "|",
        step["type"]
    )


# Prueba 3: recorrido usando escaleras
print("\nPRUEBA 3: C piso 1 -> C piso 2")

route_3 = calculate_route(
    graph,
    "PAV_C_01",
    "PAV_C_02"
)

print("Recorrido:", route_3["path"])
print("Costo:", route_3["total_cost"])

print("\nConexiones utilizadas:")

for step in route_3["steps"]:
    print(
        step["from"],
        "->",
        step["to"],
        "|",
        step["type"]
    )
