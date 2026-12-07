
import json
from pathlib import Path


# Ubicación de building_map.json
BASE_DIR = Path(__file__).resolve().parents[1]
MAP_FILE = BASE_DIR / "data" / "building_map.json"


def load_building_map() -> dict:
    """
    Carga la configuración del edificio desde JSON.
    """

    if not MAP_FILE.exists():
        raise FileNotFoundError(
            f"No se encontró el mapa del edificio: {MAP_FILE}"
        )

    with open(MAP_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def add_node(graph: dict, node_id: str, **attributes):
    """
    Registra un nodo en el grafo.
    """

    if node_id not in graph:
        graph[node_id] = {
            "id": node_id,
            "edges": [],
            **attributes
        }


def add_edge(
    graph: dict,
    origin: str,
    destination: str,
    edge_type: str,
    cost: float = 1
):
    """
    Crea una conexión bidireccional entre dos nodos.

    El costo 1 representa un tramo del grafo,
    no una distancia física en metros.
    """

    if origin not in graph or destination not in graph:
        raise ValueError(
            f"No se puede conectar {origin} con {destination}: "
            "uno de los nodos no existe."
        )

    graph[origin]["edges"].append({
        "to": destination,
        "type": edge_type,
        "cost": cost
    })

    graph[destination]["edges"].append({
        "to": origin,
        "type": edge_type,
        "cost": cost
    })


def normalize_connection(pavilion_a: str, pavilion_b: str):
    """
    Normaliza una unión para identificarla sin importar
    el orden de los pabellones.
    """

    return frozenset([pavilion_a, pavilion_b])


def build_building_graph(building_map: dict = None) -> dict:
    """
    Construye el grafo de navegación de UTP Parra 1.

    Incluye:
    - Circuito cuadrado de pabellones.
    - Uniones horizontales.
    - Tres ascensores.
    - Dos escaleras.
    - Cafetería en S1.
    - Aulas registradas en building_map.json.
    """

    if building_map is None:
        building_map = load_building_map()

    levels = building_map["building"]["levels"]
    pavilions = building_map["horizontal_layout"]["pavilions"]
    connections = building_map["horizontal_layout"]["connections"]
    vertical_connections = building_map["vertical_connections"]

    graph = {}

    # Identificar las uniones que tienen ascensor
    elevator_connections = {}

    for item in vertical_connections:

        if item["type"] == "elevator":

            connection_key = normalize_connection(
                item["between"][0],
                item["between"][1]
            )

            elevator_connections[connection_key] = item

    # 1. Crear los nodos de los pabellones
    for level in levels:

        for pavilion in pavilions:

            node_id = f"PAV_{pavilion}_{level}"

            add_node(
                graph,
                node_id,
                type="pavilion",
                pavilion=pavilion,
                level=level
            )

    # 2. Crear las conexiones horizontales
    for level in levels:

        for pavilion_a, pavilion_b in connections:

            connection_key = normalize_connection(
                pavilion_a,
                pavilion_b
            )

            junction_id = (
                f"JUNCTION_{'_'.join(sorted(connection_key))}_{level}"
            )

            elevator = elevator_connections.get(connection_key)

            add_node(
                graph,
                junction_id,
                type="junction",
                between=[pavilion_a, pavilion_b],
                level=level,
                has_elevator=elevator is not None
            )

            node_a = f"PAV_{pavilion_a}_{level}"
            node_b = f"PAV_{pavilion_b}_{level}"

            # Pabellón A -> unión
            add_edge(
                graph,
                node_a,
                junction_id,
                "corridor"
            )

            # Unión -> pabellón B
            add_edge(
                graph,
                junction_id,
                node_b,
                "corridor"
            )

            # 3. Crear el ascensor de la unión
            if elevator:

                elevator_node = f"{elevator['id']}_{level}"

                add_node(
                    graph,
                    elevator_node,
                    type="elevator",
                    elevator_id=elevator["id"],
                    between=[pavilion_a, pavilion_b],
                    level=level
                )

                add_edge(
                    graph,
                    junction_id,
                    elevator_node,
                    "elevator_access"
                )

    # 4. Crear conexiones verticales
    for item in vertical_connections:

        connection_type = item["type"]
        connection_id = item["id"]

        for level in levels:

            node_id = f"{connection_id}_{level}"

            if connection_type == "stairs":

                pavilion = item["pavilion"]

                add_node(
                    graph,
                    node_id,
                    type="stairs",
                    pavilion=pavilion,
                    position=item["position"],
                    level=level
                )

                pavilion_node = f"PAV_{pavilion}_{level}"

                add_edge(
                    graph,
                    pavilion_node,
                    node_id,
                    "stairs_access"
                )

            elif connection_type == "elevator":

                if node_id not in graph:
                    raise ValueError(
                        f"No se encontró el ascensor {node_id}"
                    )

        # Conectar niveles consecutivos
        for index in range(len(levels) - 1):

            current_level = levels[index]
            next_level = levels[index + 1]

            current_node = f"{connection_id}_{current_level}"
            next_node = f"{connection_id}_{next_level}"

            edge_type = (
                "stairs" if connection_type == "stairs"
                else "elevator"
            )

            add_edge(
                graph,
                current_node,
                next_node,
                edge_type
            )

    # 5. Registrar ubicaciones especiales
    for location in building_map.get("special_locations", []):

        if location["type"] == "cafeteria":

            cafeteria_id = location["id"]
            level = location["level"]
            pavilion = location["pavilion"]

            add_node(
                graph,
                cafeteria_id,
                type="cafeteria",
                level=level,
                pavilion=pavilion
            )

            pavilion_node = f"PAV_{pavilion}_{level}"

            add_edge(
                graph,
                pavilion_node,
                cafeteria_id,
                "location_access"
            )

    # 6. Registrar aulas
    classrooms = building_map.get("classrooms", [])

    registered_classrooms = set()

    classroom_rules = building_map.get("classroom_rules", {})
    pavilion_e_rules = classroom_rules.get("pavilion_E", {})

    for classroom in classrooms:

        code = classroom["code"].strip().upper()
        pavilion = classroom["pavilion"].strip().upper()
        level = classroom["level"].strip()
        access_node = classroom["access_node"]

        # Validar formato del código
        expected_code = f"{pavilion}{level}"

        if (
            len(code) != 5
            or code[:3] != expected_code
            or not code[3:].isdigit()
        ):
            raise ValueError(
                f"El código del aula {code} no coincide "
                "con el formato esperado."
            )

        # Validar pabellón
        if pavilion not in pavilions:
            raise ValueError(
                f"El pabellón {pavilion} del aula {code} no existe."
            )

        # Validar piso
        if level not in levels or level == "S1":
            raise ValueError(
                f"El piso {level} del aula {code} no es válido."
            )

        # Pabellón E no tiene aulas en piso 01
        if (
            pavilion == "E"
            and level == "01"
            and not pavilion_e_rules.get(
                "floor_01_has_classrooms", False
            )
        ):
            raise ValueError(
                f"No se permiten aulas en E01: {code}."
            )

        # Evitar códigos duplicados
        if code in registered_classrooms:
            raise ValueError(
                f"El aula {code} está registrada más de una vez."
            )

        registered_classrooms.add(code)

        # Validar nodo de acceso
        if access_node not in graph:
            raise ValueError(
                f"El nodo de acceso {access_node} "
                f"del aula {code} no existe."
            )

        access = graph[access_node]

        # El acceso debe ser un nodo de pabellón
        if (
            access.get("type") != "pavilion"
            or access.get("pavilion") != pavilion
            or access.get("level") != level
        ):
            raise ValueError(
                f"El nodo {access_node} no corresponde "
                f"al pabellón {pavilion}, piso {level}."
            )

        # Crear nodo del aula
        classroom_node = f"CLASSROOM_{code}"

        if classroom_node in graph:
            raise ValueError(
                f"El nodo del aula {code} ya existe."
            )

        add_node(
            graph,
            classroom_node,
            type="classroom",
            code=code,
            name=classroom.get("name", f"Aula {code}"),
            pavilion=pavilion,
            level=level,
            access_node=access_node
        )

        # Conectar aula con su acceso
        add_edge(
            graph,
            access_node,
            classroom_node,
            "classroom_access"
        )

    return graph


def get_node(graph: dict, node_id: str):
    """
    Obtiene información de un nodo.
    """

    return graph.get(node_id)


def get_neighbors(graph: dict, node_id: str) -> list:
    """
    Devuelve las conexiones disponibles de un nodo.
    """

    node = graph.get(node_id)

    if node is None:
        return []

    return node["edges"]
