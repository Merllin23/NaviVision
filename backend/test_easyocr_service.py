from PIL import Image

from app.services.easyocr_service import read_text


IMAGE_PATH = "test_text1.jpg"


print("Abriendo imagen...")


image = Image.open(
    IMAGE_PATH
).convert("RGB")


print("Ejecutando EasyOCR...")


results = read_text(
    image
)


print("\n===== RESULTADO DEL SERVICIO =====")


if not results:

    print("No se detectó ningún texto.")

else:

    for result in results:

        print(
            f"Texto: {result['text']}"
        )

        print(
            f"Confianza: {result['confidence']:.2f}"
        )

        print(
            f"Posición: {result['bounding_box']}"
        )

        print()


print("==================================")