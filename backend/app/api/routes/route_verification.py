
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.services.analysis_service import analyze_image

from app.services.route_verification_service import (
    verify_route_reference
)


router = APIRouter()


@router.post("/verify")
async def verify_route_endpoint(
    expected_type: str = Form(...),
    file: UploadFile = File(...)
):
    """
    Analiza una imagen real y verifica si contiene
    la referencia visual esperada.
    """

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No se recibió ningún archivo."
        )

    allowed_types = {
        "image/jpeg",
        "image/png",
        "image/webp"
    }

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="El archivo debe ser JPEG, PNG o WebP."
        )

    allowed_references = {
        "ascensor",
        "escaleras",
        "pasillo",
        "puerta",
        "biblioteca",
        "laboratorio",
        "oficina"
    }

    if expected_type not in allowed_references:
        raise HTTPException(
            status_code=400,
            detail="Tipo de referencia no permitido."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="La imagen está vacía."
        )

    try:
        # Analizar la imagen con los servicios existentes
        analysis = analyze_image(content)

        # Comparar el resultado con la referencia esperada
        verification = verify_route_reference(
            expected_type,
            analysis
        )

        return {
            "success": True,
            "verification": verification,
            "visual_analysis": {
                "classification": analysis["classification"],
                "landmarks": analysis["landmarks"],
                "processed_ocr": analysis["processed_ocr"]
            }
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
