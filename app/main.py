from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Smart Image Analytics API",
    description="Image processing and NDVI analytics service",
    version="1.0"
)

app.include_router(router)
