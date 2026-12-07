from PIL import Image

from app.services.trocr_service import read_text


IMAGE_PATH = "ambiente.jpg"


print("Abriendo imagen...")


image = Image.open(
    IMAGE_PATH
).convert("RGB")


print("Analizando texto con TrOCR...")


result = read_text(
    image
)


print("\n===== TEXTO DETECTADO =====")

print(result)

print("===========================")