import easyocr


IMAGE_PATH = "test_text1.jpg"


print("Cargando EasyOCR...")


reader = easyocr.Reader(
    ["en"],
    gpu=False
)


print("EasyOCR cargado correctamente.")


print("Analizando imagen...")


results = reader.readtext(
    IMAGE_PATH
)


print("\n===== TEXTO DETECTADO =====")


if not results:

    print("No se detectó ningún texto.")

else:

    for result in results:

        bounding_box = result[0]
        text = result[1]
        confidence = result[2]

        print(
            f"Texto: {text}"
        )

        print(
            f"Confianza: {confidence:.2f}"
        )

        print()


print("===========================")