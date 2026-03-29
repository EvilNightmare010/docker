from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PostItemInput(BaseModel):
    # Estructura de un item individual enviado en POST /items.
    name: str = Field(min_length=1, max_length=120, description="Nombre del item")
    price: Decimal = Field(gt=0, description="Precio mayor a 0")


class PostItemsRequest(BaseModel):
    # Request del endpoint POST /items: permite insertar uno o varios items.
    items: list[PostItemInput] = Field(min_length=1, description="Uno o mas items")


class ItemRead(BaseModel):
    # Permite construir la respuesta desde objetos ORM de SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price: Decimal
    created_at: datetime


class PostItemsResponse(BaseModel):
    # Response del endpoint POST /items.
    created_count: int
    items: list[ItemRead]


class GetItemsRequest(BaseModel):
    # Query params validados para GET /items (paginacion).
    limit: int = Field(default=100, ge=1, le=1000)
    offset: int = Field(default=0, ge=0)


class GetItemsResponse(BaseModel):
    # Response del endpoint GET /items.
    total: int
    limit: int
    offset: int
    items: list[ItemRead]