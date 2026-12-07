from app.services.translation_service import translate_to_spanish


def generate_navigation_message(
    florence_result: dict,
    processed_ocr: list,
    landmarks: list,
    classification: dict
):
    """
    Genera un mensaje de navegación utilizando
    la clasificación obtenida a partir del OCR
    y los landmarks detectados.
    """

    category = classification.get(
        "category"
    )

    code = classification.get(
        "code"
    )

    landmark = classification.get(
        "landmark"
    )

    # 1. Aula
    if category == "aula":

        if code:
            return {
                "message": f"Se detectó el aula {code}.",
                "source": "classification"
            }

        return {
            "message": "Se detectó un aula.",
            "source": "classification"
        }

    # 2. Laboratorio
    if category == "laboratorio":

        if code:
            return {
                "message": (
                    f"Se detectó el laboratorio {code}."
                ),
                "source": "classification"
            }

        return {
            "message": "Se detectó un laboratorio.",
            "source": "classification"
        }

    # 3. Oficina
    if category == "oficina":

        if code:
            return {
                "message": f"Se detectó la oficina {code}.",
                "source": "classification"
            }

        return {
            "message": "Se detectó una oficina.",
            "source": "classification"
        }

    # 4. Biblioteca
    if category == "biblioteca":
        return {
            "message": "Se detectó una biblioteca.",
            "source": "classification"
        }

    # 5. Ascensor
    if category == "ascensor":
        return {
            "message": "Se detectó un ascensor.",
            "source": "classification"
        }

    # 6. Escaleras
    if category == "escaleras":
        return {
            "message": "Se detectaron escaleras.",
            "source": "classification"
        }

    # 7. Baño
    if category == "baño":
        return {
            "message": "Se detectó un baño.",
            "source": "classification"
        }

    # 8. Salida
    if category == "salida":
        return {
            "message": "Se detectó una salida.",
            "source": "classification"
        }

    # 9. Puerta
    if category == "puerta":
        return {
            "message": "Se detectó una puerta.",
            "source": "classification"
        }

    # 10. Pasillo
    if category == "pasillo":
        return {
            "message": "Se detectó un pasillo.",
            "source": "classification"
        }

    # 11. Si no se pudo clasificar pero hay OCR
    if processed_ocr:
        return {
            "message": (
                "Se identificó la siguiente información: "
                + ", ".join(processed_ocr)
                + "."
            ),
            "source": "ocr"
        }

    # 12. Último respaldo: Florence-2
    description = florence_result.get(
        "<MORE_DETAILED_CAPTION>",
        ""
    )

    if not description:
        return {
            "message": (
                "No se pudo obtener información "
                "de la imagen."
            ),
            "source": "unknown"
        }

    translated_description = translate_to_spanish(
        description
    )

    return {
        "message": translated_description,
        "source": "florence"
    }