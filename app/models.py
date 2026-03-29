from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Item(Base):
    # Nombre exacto de la tabla solicitada en el taller.
    __tablename__ = "items"

    # Clave primaria autoincremental.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Nombre del item. Se restringe longitud para mantener calidad de datos.
    name: Mapped[str] = mapped_column(String(120), nullable=False)

    # Precio con dos decimales para manejo monetario basico.
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    # Fecha de creacion con valor por defecto generado por la BD.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )