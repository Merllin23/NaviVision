from app.services.translation_service import translate_to_spanish


text = (
    "There is a black and white logo on a dark blue background. "
    "There is a white arrow pointing down towards the bottom of the image. "
    "The arrow is pointing to the left."
)


print("\n===== TEXTO ORIGINAL =====")

print(text)


print("\n===== TRADUCCIÓN =====")

result = translate_to_spanish(
    text
)

print(result)


print("=========================")