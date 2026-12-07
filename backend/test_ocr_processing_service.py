from app.services.ocr_processing_service import process_ocr_results


test_cases = [

    [
        {
            "text": "C0410",
            "confidence": 0.95
        },
        {
            "text": "Aula",
            "confidence": 0.92
        }
    ],

    [
        {
            "text": "E04O5",
            "confidence": 0.80
        },
        {
            "text": "Aula",
            "confidence": 0.95
        }
    ],

    [
        {
            "text": "Ascensor",
            "confidence": 0.95
        }
    ],

    [
        {
            "text": "Laboratorio",
            "confidence": 0.90
        }
    ]
]


for index, ocr_results in enumerate(
    test_cases,
    start=1
):

    print(
        f"\n===== PRUEBA {index} ====="
    )

    result = process_ocr_results(
        ocr_results
    )

    for text in result:
        print(text)