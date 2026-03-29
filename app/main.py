from typing import Annotated

from fastapi import Depends, FastAPI, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Item
from .schemas import GetItemsRequest, GetItemsResponse, ItemRead, PostItemsRequest, PostItemsResponse

# Aplicacion principal expuesta por Uvicorn.
app = FastAPI(
    title="Items API",
    version="1.0.0",
    description="API de ejemplo para leer y escribir items en SQLite",
)


@app.on_event("startup")
def on_startup() -> None:
    # Crea la tabla items en el primer arranque si aun no existe.
    Base.metadata.create_all(bind=engine)


@app.get("/", tags=["health"])
def health_check() -> dict[str, str]:
    # Endpoint de verificacion basica del servicio.
    return {"status": "ok", "service": "items-api"}


@app.post("/items", response_model=PostItemsResponse, status_code=status.HTTP_201_CREATED, tags=["items"])
def create_items(payload: PostItemsRequest, db: Session = Depends(get_db)) -> PostItemsResponse:
    # Acumula entidades ORM antes de hacer commit en bloque.
    db_items: list[Item] = []

    for incoming in payload.items:
        # Se limpia el nombre para evitar espacios no deseados en persistencia.
        db_item = Item(name=incoming.name.strip(), price=incoming.price)
        db_items.append(db_item)

    # Insercion transaccional de todos los registros solicitados.
    db.add_all(db_items)
    db.commit()

    # Refresh para recuperar id y created_at generados por la BD.
    for db_item in db_items:
        db.refresh(db_item)

    return PostItemsResponse(
        created_count=len(db_items),
        items=[ItemRead.model_validate(db_item) for db_item in db_items],
    )


@app.get("/items", response_model=GetItemsResponse, tags=["items"])
def list_items(
    query: Annotated[GetItemsRequest, Depends()],
    db: Session = Depends(get_db),
) -> GetItemsResponse:
    # Total global de filas para la metadata de paginacion.
    total = db.scalar(select(func.count()).select_from(Item)) or 0

    # Consulta paginada y ordenada por id ascendente.
    rows = db.scalars(select(Item).order_by(Item.id).offset(query.offset).limit(query.limit)).all()

    return GetItemsResponse(
        total=total,
        limit=query.limit,
        offset=query.offset,
        items=[ItemRead.model_validate(row) for row in rows],
    )