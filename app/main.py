from fastapi import FastAPI
from app.api.routes_health import router as health_router
from app.api.routes_upload import router as upload_router
from app.core.config import settings
from app.api.routes_chat import router as chat_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(health_router, prefix="/health", tags=["Health"])
app.include_router(upload_router, prefix="/upload", tags=["Upload"])
app.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"]
)

@app.get("/")
def root():
    return {
        "message": f"{settings.APP_NAME} API is running",
        "version": settings.APP_VERSION
    }