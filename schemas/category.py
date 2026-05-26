from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class CategoryBase(BaseModel):
    nombre_categoria: str = Field(
        ...,
        min_length=3,
        max_length=100,
        examples=["Lacteos"]
    )

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    nombre_categoria: Optional[str] = Field(
        None,
        min_length=3,
        max_length=100
    )

class CategoryOut(CategoryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)