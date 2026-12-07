
from app.services.building_graph_service import (
    build_building_graph
)

from app.services.route_service import (
    calculate_route
)

from app.services.route_checkpoint_service import (
    generate_route_checkpoints
)


graph = build_building_graph()

route = calculate_route(
    graph,
    "PAV_F_01",
    "PAV_E_02"
)

checkpoints = generate_route_checkpoints(
    route,
    graph
)

print("\nPUNTOS DE VERIFICACIÓN:\n")

for checkpoint in checkpoints:
    print(
        f"Punto {checkpoint['checkpoint']}: "
        f"{checkpoint['description']}"
    )

    print(
        "Referencia esperada:",
        checkpoint["expected_type"]
    )
