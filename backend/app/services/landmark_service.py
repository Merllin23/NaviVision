LANDMARK_KEYWORDS = {
    "puerta": [
        "door",
        "doors",
        "puerta"
    ],

    "escaleras": [
        "stairs",
        "staircase",
        "stairway",
        "escalera",
        "escaleras"
    ],

    "ascensor": [
        "elevator",
        "lift",
        "ascensor"
    ],

    "baño": [
        "bathroom",
        "restroom",
        "toilet",
        "baño"
    ],

    "salida": [
        "exit",
        "salida"
    ],

    "pasillo": [
        "hallway",
        "corridor",
        "pasillo"
    ],

    "biblioteca": [
        "library",
        "biblioteca"
    ],

    "laboratorio": [
        "laboratory",
        "lab",
        "laboratorio"
    ],

    "oficina": [
        "office",
        "oficina"
    ]
}


def detect_landmarks(
    description: str
):
    """
    Detecta landmarks relevantes a partir
    de la descripción generada por Florence-2.
    """

    if not description:
        return []

    description_lower = description.lower()

    detected_landmarks = []

    for landmark, keywords in LANDMARK_KEYWORDS.items():

        for keyword in keywords:

            if keyword in description_lower:

                detected_landmarks.append(
                    landmark
                )

                break

    return detected_landmarks