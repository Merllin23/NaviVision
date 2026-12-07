
import heapq


def calculate_route(
    graph: dict,
    origin: str,
    destination: str
) -> dict:
    """
    Calcula la ruta de menor costo entre dos nodos
    utilizando el algoritmo de Dijkstra.
    """

    if origin not in graph:
        raise ValueError(
            f"El punto de origen '{origin}' no existe en el grafo."
        )

    if destination not in graph:
        raise ValueError(
            f"El destino '{destination}' no existe en el grafo."
        )

    distances = {
        node_id: float("inf")
        for node_id in graph
    }

    previous = {}

    distances[origin] = 0

    priority_queue = [(0, origin)]

    while priority_queue:

        current_cost, current_node = heapq.heappop(
            priority_queue
        )

        # Ignorar rutas que ya tienen un costo superior
        if current_cost > distances[current_node]:
            continue

        # Ya encontramos el destino
        if current_node == destination:
            break

        for edge in graph[current_node]["edges"]:

            neighbor = edge["to"]
            edge_cost = edge["cost"]

            new_cost = current_cost + edge_cost

            if new_cost < distances[neighbor]:

                distances[neighbor] = new_cost

                previous[neighbor] = {
                    "node": current_node,
                    "edge": edge
                }

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    # Comprobar si existe una ruta
    if distances[destination] == float("inf"):
        raise ValueError(
            f"No existe una ruta entre '{origin}' "
            f"y '{destination}'."
        )

    # Reconstruir el recorrido
    path = []
    steps = []

    current_node = destination

    while current_node != origin:

        path.append(current_node)

        previous_data = previous[current_node]

        previous_node = previous_data["node"]
        edge = previous_data["edge"]

        steps.append({
            "from": previous_node,
            "to": current_node,
            "type": edge["type"],
            "cost": edge["cost"]
        })

        current_node = previous_node

    path.append(origin)

    path.reverse()
    steps.reverse()

    return {
        "origin": origin,
        "destination": destination,
        "path": path,
        "steps": steps,
        "total_cost": distances[destination]
    }
