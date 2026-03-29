import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# URL de conexion a base de datos.
# Por defecto usa SQLite local en el archivo items.db.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./items.db")

# Para SQLite y FastAPI se desactiva check_same_thread para permitir
# que la sesion se utilice correctamente en el ciclo de vida del request.
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

# Engine principal que administra conexiones a la BD.
engine = create_engine(DATABASE_URL, connect_args=connect_args)

# Fabrica de sesiones transaccionales para operaciones CRUD.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    # Clase base de la que heredan todos los modelos ORM.
    pass


def get_db():
    # Dependencia de FastAPI: entrega una sesion y garantiza su cierre.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()