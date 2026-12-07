from io import BytesIO

from PIL import Image

from app.services.florence_service import analyze_image as analyze_with_florence
from app.services.easyocr_service import read_text
from app.services.ocr_processing_service import process_ocr_results
from app.services.landmark_service import detect_landmarks
from app.services.classification_service import classify_location
from app.services.navigation_service import generate_navigation_message


def analyze_image(image_bytes: bytes):

    image = Image.open(
        BytesIO(image_bytes)
    ).convert("RGB")

    # Analizar imagen con Florence-2
    florence_result = analyze_with_florence(
        image
    )

    # Detectar y reconocer texto con EasyOCR
    ocr_result = read_text(
        image
    )

    # Filtrar y procesar el texto detectado
    processed_ocr_result = process_ocr_results(
        ocr_result
    )

    # Detectar landmarks a partir de Florence-2
    description = florence_result.get(
        "<MORE_DETAILED_CAPTION>",
        ""
    )

    landmarks = detect_landmarks(
        description
    )

    # Clasificar el elemento detectado
    classification = classify_location(
        landmarks,
        processed_ocr_result
    )

    # Generar mensaje para el usuario
    navigation_result = generate_navigation_message(
        florence_result,
        processed_ocr_result,
        landmarks,
        classification
    )

    return {
        "florence": florence_result,
        "ocr": ocr_result,
        "processed_ocr": processed_ocr_result,
        "landmarks": landmarks,
        "classification": classification,
        "navigation": navigation_result
    }