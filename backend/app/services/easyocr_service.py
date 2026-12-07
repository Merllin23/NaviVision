import easyocr
import numpy as np


print("Cargando EasyOCR...")

reader = easyocr.Reader(
    ["en"],
    gpu=False
)

print("EasyOCR cargado correctamente.")


def read_text(image):
    """
    Detecta y reconoce texto presente
    en una imagen PIL.
    """

    # Convertir PIL Image a NumPy
    image_array = np.array(
        image
    )

    # Ejecutar EasyOCR
    results = reader.readtext(
        image_array
    )

    detected_text = []

    for result in results:

        # Convertir las coordenadas de NumPy
        # a números normales de Python
        bounding_box = [
            [
                int(point[0]),
                int(point[1])
            ]
            for point in result[0]
        ]

        text = result[1]

        confidence = float(
            result[2]
        )

        detected_text.append(
            {
                "text": text,
                "confidence": confidence,
                "bounding_box": bounding_box
            }
        )

    return detected_text