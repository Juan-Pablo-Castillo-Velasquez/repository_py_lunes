from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class ProductBase(BaseModel):
    nombre: str = Field(..., max_length=70, min_length=3)
    stock: int = Field(..., ge=0)
    precio: float = Field(..., ge=0)

    # FK simulada hacia Category.id
    category_id: int = Field(
        ...,
        examples=[1],
        description="Llave foránea simulada hacia Category.id"
    )

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    nombre: Optional[str] = None
    stock: Optional[int] = None
    precio: Optional[float] = None
    category_id: Optional[int] = None

class ProductOut(ProductBase):
    id: int

    # Relación simulada
    categoria: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)