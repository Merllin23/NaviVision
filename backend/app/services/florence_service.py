import torch

from PIL import Image
from transformers import AutoProcessor, AutoModelForCausalLM


MODEL_NAME = "microsoft/Florence-2-base-ft"

DEVICE = "cpu"
TORCH_DTYPE = torch.float32


print("Cargando Florence-2...")

processor = AutoProcessor.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=TORCH_DTYPE,
    trust_remote_code=True
).to(DEVICE)

model.eval()

print("Florence-2 cargado correctamente.")


def analyze_image(image: Image.Image):

    prompt = "<MORE_DETAILED_CAPTION>"

    inputs = processor(
        text=prompt,
        images=image,
        return_tensors="pt"
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    generated_ids = model.generate(
        input_ids=inputs["input_ids"],
        pixel_values=inputs["pixel_values"],
        max_new_tokens=512,
        do_sample=False,
        num_beams=3
    )

    generated_text = processor.batch_decode(
        generated_ids,
        skip_special_tokens=False
    )[0]

    result = processor.post_process_generation(
        generated_text,
        task=prompt,
        image_size=image.size
    )

    return result