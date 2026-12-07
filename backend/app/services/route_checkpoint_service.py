
def generate_route_checkpoints(route: dict, graph: dict) -> list:
    """
    Identifica los puntos importantes de una ruta
    que requieren verificación visual.
    """

    checkpoints = []

    for index, step in enumerate(route["steps"]):

        edge_type = step["type"]

        origin = graph[step["from"]]
        destination = graph[step["to"]]

        checkpoint = None

        # Acceso a ascensor
        if edge_type == "elevator_access":

            if destination["type"] == "elevator":
                checkpoint = {
                    "expected_type": "ascensor",
                    "description": "Identificar el ascensor."
                }

        # Acceso a escaleras
        elif edge_type == "stairs_access":

            if destination["type"] == "stairs":
                checkpoint = {
                    "expected_type": "escaleras",
                    "description": "Identificar las escaleras."
                }

        # Acceso a un destino especial
        elif edge_type == "location_access":

            checkpoint = {
                "expected_type": destination["type"],
                "description": (
                    f"Identificar {destination.get('name', 'el destino')}."
                )
            }

        if checkpoint:

            checkpoints.append({
                "checkpoint": len(checkpoints) + 1,
                "route_step": index + 1,
                "from": step["from"],
                "to": step["to"],
                "expected_type": checkpoint["expected_type"],
                "description": checkpoint["description"]
            })

    return checkpoints
