
from app.services.building_graph_service import (
    build_building_graph
)

from app.services.route_service import (
    calculate_route
)

from app.services.route_instruction_service import (
    generate_route_instructions
)


graph = build_building_graph()

route = calculate_route(
    graph,
    "PAV_F_01",
    "PAV_E_02"
)

instructions = generate_route_instructions(
    route,
    graph
)

print("\nINSTRUCCIONES DE NAVEGACIÓN:\n")

for instruction in instructions:
    print(
        f"{instruction['step']}. "
        f"{instruction['message']}"
    )
