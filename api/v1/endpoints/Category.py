from typing import List
from fastapi import APIRouter, status, HTTPException
from schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryOut
)

# Base de datos simulada
category_data = [
    {
        "id": 1,
        "nombre_categoria": "Lacteos"
    },
    {
        "id": 2,
        "nombre_categoria": "Aseo"
    }
]

router = APIRouter()

# Obtener todas las categorías
@router.get("/", response_model=List[CategoryOut])
async def obtener_categorias():
    return category_data

# Obtener categoría por ID
@router.get("/{id}", response_model=CategoryOut)
async def obtener_categoria(id: int):

    categoria = next(
        (c for c in category_data if c["id"] == id),
        None
    )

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
async def crear_categoria(categoria: CategoryCreate):

    nuevo_id = (
        max(c["id"] for c in category_data) + 1
        if category_data
        else 1
    )

    nueva_categoria = {
        **categoria.model_dump(),
        "id": nuevo_id
    }

    category_data.append(nueva_categoria)

    return nueva_categoria

# Actualizar categoría
@router.put("/{id}", response_model=CategoryOut)
async def actualizar_categoria(
    id: int,
    categoria: CategoryUpdate
):

    for i, c in enumerate(category_data):

        if c["id"] == id:

            update_data = categoria.model_dump(
                exclude_unset=True
            )

            category_data[i].update(update_data)

            return category_data[i]

    raise HTTPException(
        status_code=404,
        detail="Categoría no encontrada"
    )

# Eliminar categoría
@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def eliminar_categoria(id: int):

    for i, c in enumerate(category_data):

        if c["id"] == id:
            category_data.pop(i)
            return

    raise HTTPException(
        status_code=404,
        detail="Categoría no encontrada"
    )