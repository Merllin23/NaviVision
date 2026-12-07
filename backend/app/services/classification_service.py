def classify_location(
    landmarks: list,
    processed_ocr: list
):
    """
    Clasifica el elemento principal detectado
    utilizando landmarks y texto OCR.
    """

    # --------------------------------------------------
    # 1. Buscar información del OCR
    # --------------------------------------------------

    detected_type = None
    detected_code = None

    for text in processed_ocr:

        text_lower = text.lower()

        if text_lower.startswith("tipo:"):
            detected_type = text.split(
                ":",
                1
            )[1].strip()

        elif text_lower.startswith("código:"):
            detected_code = text.split(
                ":",
                1
            )[1].strip()

    # --------------------------------------------------
    # 2. Priorizar información específica del OCR
    # --------------------------------------------------

    if detected_type:

        if detected_type == "aula":
            return {
                "category": "aula",
                "code": detected_code,
                "landmark": "puerta" if "puerta" in landmarks else None
            }

        if detected_type == "laboratorio":
            return {
                "category": "laboratorio",
                "code": detected_code,
                "landmark": "puerta" if "puerta" in landmarks else None
            }

        if detected_type == "oficina":
            return {
                "category": "oficina",
                "code": detected_code,
                "landmark": "puerta" if "puerta" in landmarks else None
            }

        if detected_type == "biblioteca":
            return {
                "category": "biblioteca",
                "code": detected_code,
                "landmark": "puerta" if "puerta" in landmarks else None
            }

        if detected_type == "ascensor":
            return {
                "category": "ascensor",
                "code": detected_code,
                "landmark": "ascensor"
            }

        if detected_type == "escaleras":
            return {
                "category": "escaleras",
                "code": detected_code,
                "landmark": "escaleras"
            }

        if detected_type == "baño":
            return {
                "category": "baño",
                "code": detected_code,
                "landmark": "baño"
            }

        if detected_type == "salida":
            return {
                "category": "salida",
                "code": detected_code,
                "landmark": "salida"
            }

    # --------------------------------------------------
    # 3. Si no hay OCR suficiente, utilizar landmarks
    # --------------------------------------------------

    if landmarks:

        priority = [
            "ascensor",
            "escaleras",
            "salida",
            "baño",
            "biblioteca",
            "laboratorio",
            "oficina",
            "puerta",
            "pasillo"
        ]

        for landmark in priority:

            if landmark in landmarks:

                return {
                    "category": landmark,
                    "code": None,
                    "landmark": landmark
                }

    # --------------------------------------------------
    # 4. No se pudo clasificar
    # --------------------------------------------------

    return {
        "category": "desconocido",
        "code": detected_code,
        "landmark": None
    }