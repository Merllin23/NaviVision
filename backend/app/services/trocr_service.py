import torch

from PIL import Image, ImageEnhance, ImageOps

from transformers import (
    TrOCRProcessor,
    VisionEncoderDecoderModel
)


MODEL_NAME = "microsoft/trocr-base-printed"

DEVICE = "cpu"


print("Cargando TrOCR...")


processor = TrOCRProcessor.from_pretrained(
    MODEL_NAME
)


model = VisionEncoderDecoderModel.from_pretrained(
    MODEL_NAME
).to(DEVICE)


model.eval()


print("TrOCR cargado correctamente.")


def preprocess_image(
    image: Image.Image
):
    """
    Prepara la imagen antes de enviarla a TrOCR.
    """

    # Convertir a RGB
    image = image.convert("RGB")


    # Convertir a escala de grises
    image = ImageOps.grayscale(
        image
    )


    # Aumentar el contraste
    contrast = ImageEnhance.Contrast(
        image
    )

    image = contrast.enhance(
        2.0
    )


    # Redimensionar la imagen
    width, height = image.size

    new_width = width * 2
    new_height = height * 2

    image = image.resize(
        (new_width, new_height),
        Image.Resampling.LANCZOS
    )


    # Volver a RGB porque TrOCR
    # trabaja mejor con este formato
    image = image.convert("RGB")


    return image


def read_text(
    image: Image.Image
):
    """
    Reconoce texto utilizando TrOCR.
    """

    # Preprocesar imagen
    image = preprocess_image(
        image
    )


    # Preparar imagen para TrOCR
    pixel_values = processor(
        images=image,
        return_tensors="pt"
    ).pixel_values


    pixel_values = pixel_values.to(
        DEVICE
    )


    # Generar texto
    with torch.no_grad():

        generated_ids = model.generate(
            pixel_values,
            max_new_tokens=128
        )


    # Convertir resultado a texto
    generated_text = processor.batch_decode(
        generated_ids,
        skip_special_tokens=True
    )[0]


    return generated_text.strip()