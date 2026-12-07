
def verify_route_reference(
    expected_type: str,
    analysis: dict
) -> dict:
    """
    Compara el punto de referencia esperado
    con los elementos detectados en la imagen.
    """

    classification = analysis.get(
        "classification",
        {}
    )

    landmarks = analysis.get(
        "landmarks",
        []
    )

    processed_ocr = analysis.get(
        "processed_ocr",
        []
    )

    detected_category = classification.get(
        "category"
    )

    # Referencias que pueden comprobarse
    # mediante clasificación visual.
    visual_references = {
        "ascensor": ["ascensor"],
        "escaleras": ["escaleras"],
        "pasillo": ["pasillo"],
        "puerta": ["puerta"],
        "biblioteca": ["biblioteca"],
        "laboratorio": ["laboratorio"],
        "oficina": ["oficina"]
    }

    # Verificar si existe coincidencia
    accepted_categories = visual_references.get(
        expected_type,
        []
    )

    matched = (
        detected_category in accepted_categories
        or expected_type in landmarks
    )

    if matched:
        return {
            "verified": True,
            "expected": expected_type,
            "detected": detected_category,
            "message": (
                f"Se reconoció la referencia esperada: "
                f"{expected_type}."
            )
        }

    return {
        "verified": False,
        "expected": expected_type,
        "detected": detected_category,
        "message": (
            "No se pudo confirmar el punto de referencia. "
            "Intenta tomar otra imagen."
        )
    }
