import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)


MODEL_NAME = "Helsinki-NLP/opus-mt-en-es"

DEVICE = "cpu"


print("Cargando modelo de traducción inglés-español...")


tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME
).to(DEVICE)


model.eval()


print("Modelo de traducción cargado correctamente.")


def translate_to_spanish(
    text: str
):

    if not text:

        return ""


    inputs = tokenizer(
        text,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=512
    )


    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }


    with torch.no_grad():

        generated_ids = model.generate(
            **inputs,
            max_new_tokens=256,
            num_beams=4
        )


    translated_text = tokenizer.decode(
        generated_ids[0],
        skip_special_tokens=True
    )


    return translated_text