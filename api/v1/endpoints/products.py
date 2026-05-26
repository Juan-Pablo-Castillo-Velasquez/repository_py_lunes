from typing import List

from fastapi import APIRouter, status, HTTPException
from schemas.product import ProductCreate, ProductUpdate, ProductOut
from api.v1.endpoints.Category import category_data

# Base de datos simulada
productos = [
    {
        "id": 1,
        "nombre": "Lapiz No.2",
        "stock": 5,
        "precio": 2000,
        "category_id": 1
    },
    {
        "id": 2,
        "nombre": "Borrador Miga Pan",
        "stock": 10,
        "precio": 1200,
        "category_id": 2
    }
]

router = APIRouter()

# Consulta general
@router.get("/", response_model=List[ProductOut])
async def obtener_productos():
    return productos


# Consulta específica
@router.get("/{id}", response_model=ProductOut)
async def obtener_producto(id: int):

    producto = next((p for p in productos if p["id"] == id), None)

    if not producto:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return producto


# Crear producto
@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def crear_producto(new_product: ProductCreate):

    # Validación de llave foránea
    categoria = next(
        (c for c in category_data if c["id"] == new_product.category_id),
        None
    )

    if not categoria:
        raise HTTPException(
            status_code=400,
            detail="La categoría no existe"
        )

    nuevo_id = max(p["id"] for p in productos) + 1 if productos else 1

    nuevo_producto = {
        **new_product.model_dump(),
        "id": nuevo_id
    }

    productos.append(nuevo_producto)

    return nuevo_producto


# Actualizar producto
@router.put("/{id}", response_model=ProductOut)
async def actualizar_producto(id: int, producto: ProductUpdate):

    for i, p in enumerate(productos):

        if p["id"] == id:

            update_data = producto.model_dump(exclude_unset=True)

            if "category_id" in update_data:

                categoria = next(
                    (c for c in category_data if c["id"] == update_data["category_id"]),
                    None
                )

                if not categoria:
                    raise HTTPException(
                        status_code=400,
                        detail="La categoría no existe"
                    )

            productos[i].update(update_data)

            return productos[i]

    raise HTTPException(
        status_code=404,
        detail="Producto no encontrado"
    )


# Eliminar producto
@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_producto(producto_id: int):

    for i, p in enumerate(productos):

        if p["id"] == producto_id:
            productos.pop(i)
            return

    raise HTTPException(
        status_code=404,
        detail="Producto no encontrado"
    )