from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.analysis_service import analyze_image


router = APIRouter()


@router.get("/test")
def test_analysis():

    return {
        "status": "ok",
        "message": "Módulo de análisis funcionando"
    }


@router.post("/image")
async def analyze_image_endpoint(
    file: UploadFile = File(...)
):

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
            detail="El archivo debe ser una imagen JPEG, PNG o WebP."
        )


    content = await file.read()


    if not content:

        raise HTTPException(
            status_code=400,
            detail="La imagen está vacía."
        )


    analysis = analyze_image(
        content
    )


    return {
        "status": "success",

        "image": {
            "filename": file.filename,
            "content_type": file.content_type,
            "size": len(content)
        },

        "analysis": analysis
    }