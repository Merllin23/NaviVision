from app.services.classification_service import classify_location


test_cases = [

    {
        "name": "Puerta de aula",
        "landmarks": ["puerta"],
        "processed_ocr": [
            "Código: C0410",
            "Tipo: aula"
        ]
    },

    {
        "name": "Ascensor",
        "landmarks": ["ascensor"],
        "processed_ocr": [
            "Tipo: ascensor"
        ]
    },

    {
        "name": "Escaleras",
        "landmarks": ["escaleras"],
        "processed_ocr": []
    },

    {
        "name": "Puerta sin cartel",
        "landmarks": ["puerta"],
        "processed_ocr": []
    }
]


for test in test_cases:

    print(
        f"\n===== {test['name']} ====="
    )

    result = classify_location(
        test["landmarks"],
        test["processed_ocr"]
    )

    print(result)