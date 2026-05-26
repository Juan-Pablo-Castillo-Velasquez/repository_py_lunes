from typing import List
from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryOut
)
from database import get_db
from models import Category

router = APIRouter()

# Obtener todas las categorías
@router.get("/", response_model=List[CategoryOut])
async def obtener_categorias(db: Session = Depends(get_db)):
    categorias = db.scalars(select(Category)).all()
    return categorias

# Obtener categoría por ID
@router.get("/{id}", response_model=CategoryOut)
async def obtener_categoria(id: int, db: Session = Depends(get_db)):
    categoria = db.get(Category, id)

    if not categoria:
        raise HTTPException(
            status_code=404,
            detail="Categoría no encontrada"
        )

    return categoria

# Crear categoría
@router.post(
    "/",
    response_model=CategoryOut,
    status_code=status.HTTP_201_CREATED
)
async def crear_categoria(categoria: CategoryCreate, db: Session = Depends(get_db)):
    nueva_categoria = Category(**categoria.model_dump())
    db.add(nueva_categoria)
    db.commit()
    db.refresh(nueva_categoria)
    return nueva_categoria

# Actualizar categoría
@router.put("/{id}", response_model=CategoryOut)
async def actualizar_categoria(
    id: int,
    categoria: CategoryUpdate,
    db: Session = Depends(get_db)
):
    categoria_db = db.get(Category, id)

    if not categoria_db:
        raise HTTPException(
            status_code=404,
            detail="Categoría no encontrada"
        )

    update_data = categoria.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(categoria_db, key, value)

    db.commit()
    db.refresh(categoria_db)
    return categoria_db

# Eliminar categoría
@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def eliminar_categoria(id: int, db: Session = Depends(get_db)):
    categoria_db = db.get(Category, id)

    if not categoria_db:
        raise HTTPException(
            status_code=404,
            detail="Categoría no encontrada"
        )

    db.delete(categoria_db)
    db.commit()