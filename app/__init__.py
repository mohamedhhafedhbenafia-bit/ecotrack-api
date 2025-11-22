from fastapi import FastAPI

app = FastAPI(
    title="EcoTrack API",
    version="1.0.0",
    description="API pour le suivi d'indicateurs environnementaux locaux (projet EcoTrack).",
)


@app.get("/")
def read_root():
    return {"message": "EcoTrack API is running 🚀"}
