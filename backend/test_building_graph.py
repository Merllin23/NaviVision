
from app.services.building_graph_service import (
    build_building_graph,
    get_neighbors
)


graph = build_building_graph()

print("Nodos generados:", len(graph))

print("\nConexiones del pabellón C en piso 1:")

for edge in get_neighbors(graph, "PAV_C_01"):
    print(edge)

print("\nConexiones del ascensor F-E en piso 1:")

for edge in get_neighbors(graph, "ELEVATOR_FE_01"):
    print(edge)

print("\nConexiones de las escaleras C en piso 1:")

for edge in get_neighbors(graph, "STAIR_C_01"):
    print(edge)

print("\nCafetería:")

for edge in get_neighbors(graph, "CAFETERIA"):
    print(edge)
