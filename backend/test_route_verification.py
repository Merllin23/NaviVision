
from app.services.route_verification_service import (
    verify_route_reference
)


# Caso 1: se detecta un ascensor
analysis_1 = {
    "classification": {
        "category": "ascensor"
    },
    "landmarks": ["ascensor"],
    "processed_ocr": []
}

result_1 = verify_route_reference(
    "ascensor",
    analysis_1
)

print("\nPRUEBA 1: ASCENSOR")
print(result_1)


# Caso 2: se detectan escaleras
analysis_2 = {
    "classification": {
        "category": "escaleras"
    },
    "landmarks": ["escaleras"],
    "processed_ocr": []
}

result_2 = verify_route_reference(
    "escaleras",
    analysis_2
)

print("\nPRUEBA 2: ESCALERAS")
print(result_2)


# Caso 3: se esperaba un ascensor,
# pero se detectó una puerta.
analysis_3 = {
    "classification": {
        "category": "puerta"
    },
    "landmarks": ["puerta"],
    "processed_ocr": []
}

result_3 = verify_route_reference(
    "ascensor",
    analysis_3
)

print("\nPRUEBA 3: REFERENCIA INCORRECTA")
print(result_3)
