from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL de la base SQLite (fichier ecotrack.db à la racine du projet)
DATABASE_URL = "sqlite:///./ecotrack.db"

# Création du moteur de base de données
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # nécessaire pour SQLite avec FastAPI
)

# Session pour interagir avec la BDD
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe de base pour les modèles SQLAlchemy
Base = declarative_base()


# Dépendance FastAPI pour obtenir une session de BDD dans les endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

