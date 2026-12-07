
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes.analysis import router as analysis_router
from app.api.routes.navigation import router as navigation_router
from app.api.routes.route_verification import (
    router as route_verification_router
)


app = FastAPI(title="NaviVision API")


# Rutas del análisis de imágenes
app.include_router(
    analysis_router,
    prefix="/api/analyze",
    tags=["Analysis"]
)


# Rutas de navegación
app.include_router(
    navigation_router,
    prefix="/api/navigation",
    tags=["Navigation"]
)


# Verificación visual de navegación
app.include_router(
    route_verification_router,
    prefix="/api/navigation",
    tags=["Route Verification"]
)


# Ubicación de la carpeta principal NaviVision
BASE_DIR = Path(__file__).resolve().parents[2]

# Ubicación del frontend
FRONTEND_DIR = BASE_DIR / "frontend"


# Servir el frontend desde FastAPI
# IMPORTANTE: debe registrarse al final
app.mount(
    "/",
    StaticFiles(directory=str(FRONTEND_DIR), html=True),
    name="frontend"
)
