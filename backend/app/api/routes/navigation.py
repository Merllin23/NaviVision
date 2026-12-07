
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.building_graph_service import (
    build_building_graph
)

from app.services.route_checkpoint_service import (
    generate_route_checkpoints
)

from app.services.route_service import (
    calculate_route
)

from app.services.route_instruction_service import (
    generate_route_instructions
)


router = APIRouter()

# Construir el grafo al iniciar el módulo
BUILDING_GRAPH = build_building_graph()


class RouteRequest(BaseModel):
    origin: str
    destination: str



@router.get("/locations")
def get_locations():
    """
    Devuelve los lugares disponibles para navegación:
    pabellones, cafetería y aulas registradas.
    """

    locations = []

    for node_id, node in BUILDING_GRAPH.items():

        node_type = node["type"]

        if node_type not in [
            "pavilion",
            "cafeteria",
            "classroom"
        ]:
            continue

        pavilion = node.get("pavilion")
        level = node.get("level")

        if node_type == "cafeteria":

            name = "Cafetería - Subterráneo S1"

        elif node_type == "classroom":

            name = (
                f"{node.get('name', node['code'])} "
                f"- Pabellón {pavilion} - Piso {level}"
            )

        else:

            name = f"Pabellón {pavilion} - Piso {level}"

        location = {
            "id": node_id,
            "name": name,
            "type": node_type,
            "pavilion": pavilion,
            "level": level
        }

        if node_type == "classroom":
            location["code"] = node["code"]

        locations.append(location)

    locations.sort(
        key=lambda item: (
            item["type"] != "classroom",
            item.get("pavilion") or "",
            item.get("level") or "",
            item.get("code") or ""
        )
    )

    return {
        "total": len(locations),
        "locations": locations
    }



@router.post("/route")
def create_route(request: RouteRequest):
    """
    Calcula una ruta, genera instrucciones
    y determina los puntos de verificación visual.
    """

    try:

        # Calcular la ruta
        route = calculate_route(
            BUILDING_GRAPH,
            request.origin,
            request.destination
        )

        # Generar instrucciones
        instructions = generate_route_instructions(
            route,
            BUILDING_GRAPH
        )

        # Generar puntos de verificación visual
        checkpoints = generate_route_checkpoints(
            route,
            BUILDING_GRAPH
        )

        return {
            "success": True,
            "route": route,
            "instructions": instructions,
            "checkpoints": checkpoints
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
