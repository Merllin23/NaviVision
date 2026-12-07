from PIL import Image

from app.services.florence_service import analyze_image


IMAGE_PATH = "test_image.jpg"


print("Abriendo imagen...")

image = Image.open(IMAGE_PATH).convert("RGB")

print("Analizando imagen con Florence-2...")

result = analyze_image(image)

print("\n===== RESULTADO =====")
print(result)
print("====================")