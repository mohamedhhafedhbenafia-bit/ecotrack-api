from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.staticfiles import StaticFiles
import os

from .database import Base, engine
from . import models
from .routers.users import router as users_router
from .routers.auth import router as auth_router
from .routers.zones import router as zones_router
from .routers.indicators import router as indicators_router




app = FastAPI(
    title="EcoTrack API",
    version="1.0.0",
    description="API pour le suivi d'indicateurs environnementaux locaux (projet EcoTrack).",
)

Base.metadata.create_all(bind=engine)

# Mount static files
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Include routers
app.include_router(users_router)
app.include_router(auth_router)
app.include_router(zones_router)
app.include_router(indicators_router)

@app.get("/")
def read_root():
    return {"message": "EcoTrack API is running 🚀"}


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="EcoTrack API",
        version="1.0.0",
        description="API pour le suivi des indicateurs environnementaux",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    }
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
