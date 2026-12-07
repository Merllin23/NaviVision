
def generate_route_instructions(route: dict, graph: dict) -> list:
    """
    Convierte los pasos técnicos de una ruta en
    instrucciones comprensibles para el usuario.
    """

    instructions = []

    for index, step in enumerate(route["steps"]):

        origin = graph[step["from"]]
        destination = graph[step["to"]]

        edge_type = step["type"]

        origin_level = origin.get("level")
        destination_level = destination.get("level")

        # Recorrido por pasillo
        if edge_type == "corridor":

            if destination["type"] == "junction":

                between = destination.get("between", [])

                if len(between) == 2:
                    message = (
                        f"Avanza hacia la intersección "
                        f"entre los pabellones {between[0]} "
                        f"y {between[1]}."
                    )
                else:
                    message = (
                        "Continúa hacia la siguiente intersección."
                    )

            elif destination["type"] == "pavilion":

                pavilion = destination.get("pavilion")

                message = (
                    f"Continúa por el pasillo hacia "
                    f"el pabellón {pavilion}."
                )

            else:
                message = "Continúa por el pasillo."

        # Acceso al ascensor
        elif edge_type == "elevator_access":

            if destination["type"] == "elevator":

                message = (
                    "Dirígete al ascensor ubicado "
                    "en esta intersección."
                )

            elif origin["type"] == "elevator":

                message = (
                    "Al salir del ascensor, "
                    "continúa hacia el pasillo."
                )

            else:
                message = (
                    "Continúa hacia el acceso del ascensor."
                )

        # Desplazamiento vertical en ascensor
        elif edge_type == "elevator":

            if origin_level != destination_level:
                message = (
                    f"Utiliza el ascensor para llegar "
                    f"al piso {destination_level}."
                )
            else:
                message = "Continúa utilizando el ascensor."

        # Acceso a escaleras
        elif edge_type == "stairs_access":

            if destination["type"] == "stairs":
                message = (
                    "Dirígete a las escaleras "
                    "del pabellón."
                )
            else:
                message = "Continúa hacia el pasillo."

        # Desplazamiento por escaleras
        elif edge_type == "stairs":

            if origin_level != destination_level:
                message = (
                    f"Sube o baja por las escaleras "
                    f"hasta el piso {destination_level}."
                )
            else:
                message = "Continúa por las escaleras."

        # Acceso a ubicaciones especiales
        elif edge_type == "location_access":

            location_name = destination.get(
                "name",
                destination.get("type", "destino")
            )

            message = f"Dirígete hacia {location_name}."

        # Acceso a un aula
        elif edge_type == "classroom_access":

            code = destination.get("code", "")

            message = (
                f"Continúa hasta el sector del aula {code}."
            )

        else:
            message = "Continúa hacia el siguiente punto."

        instructions.append({
            "step": index + 1,
            "message": message,
            "from": step["from"],
            "to": step["to"],
            "type": edge_type
        })

    # Identificar el destino final
    destination_id = route.get("destination")
    destination = graph.get(destination_id, {})

    if destination.get("type") == "classroom":

        code = destination.get("code", "")

        arrival_message = (
            f"Has llegado al sector del aula {code}. "
            "Confirma visualmente la puerta del aula."
        )

    elif destination.get("type") == "cafeteria":

        arrival_message = (
            "Has llegado al sector de la cafetería."
        )

    elif destination.get("type") == "pavilion":

        pavilion = destination.get("pavilion")
        level = destination.get("level")

        arrival_message = (
            f"Has llegado al pabellón {pavilion}, "
            f"piso {level}."
        )

    else:
        arrival_message = "Has llegado a tu destino."

    instructions.append({
        "step": len(instructions) + 1,
        "message": arrival_message,
        "type": "arrival"
    })

    return instructions
