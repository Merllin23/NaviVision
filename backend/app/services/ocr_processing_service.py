import re


LANDMARK_TYPES = [
    "aula",
    "laboratorio",
    "oficina",
    "biblioteca",
    "baño",
    "salon",
    "salón",
    "ascensor",
    "escaleras",
    "escalera",
    "salida"
]


def normalize_environment_code(text: str):
    """
    Normaliza códigos de ambientes.

    Ejemplos:
    E04O5 -> E0405
    C04O5 -> C0405
    """

    pattern = r"\b([A-Z])([0-9O]{3,4})\b"

    match = re.search(
        pattern,
        text.upper()
    )

    if not match:
        return text

    code = match.group(0)

    normalized_code = code.replace(
        "O",
        "0"
    )

    return text.replace(
        code,
        normalized_code
    )


def extract_environment_code(text: str):
    """
    Extrae códigos de ambientes como:

    C0410
    E0405
    B0215
    """

    pattern = r"\b[A-Z][0-9O]{3,4}\b"

    match = re.search(
        pattern,
        text.upper()
    )

    if not match:
        return None

    code = match.group(0)

    return code.replace(
        "O",
        "0"
    )


def detect_text_type(text: str):
    """
    Determina si el texto corresponde
    a un tipo de espacio o referencia.
    """

    text_lower = text.lower()

    for landmark_type in LANDMARK_TYPES:

        if landmark_type in text_lower:

            if landmark_type in [
                "salon",
                "salón"
            ]:
                return "aula"

            return landmark_type

    return None


def process_ocr_results(
    ocr_results: list
):
    """
    Procesa los resultados de EasyOCR
    y extrae información útil para navegación.
    """

    processed_texts = []

    detected_code = None
    detected_type = None

    for result in ocr_results:

        text = result["text"].strip()
        confidence = result["confidence"]

        if confidence < 0.50:
            continue

        # ------------------------------------------
        # Detectar código de ambiente
        # ------------------------------------------

        code = extract_environment_code(
            text
        )

        if code:

            detected_code = code

        # ------------------------------------------
        # Detectar tipo de espacio
        # ------------------------------------------

        text_type = detect_text_type(
            text
        )

        if text_type:

            detected_type = text_type

    # ----------------------------------------------
    # Construir información estructurada
    # ----------------------------------------------

    if detected_code:

        processed_texts.append(
            f"Código: {detected_code}"
        )

    if detected_type:

        processed_texts.append(
            f"Tipo: {detected_type}"
        )

    return processed_texts