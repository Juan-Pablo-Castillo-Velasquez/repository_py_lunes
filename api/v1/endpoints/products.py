from typing import List

from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload
from schemas.product import ProductCreate, ProductUpdate, ProductOut
from database import get_db
from models import Product, Category

router = APIRouter()


def _product_to_dict(product: Product) -> dict:
    return {
        "id": product.id,
        "nombre": product.nombre,
        "stock": product.stock,
        "precio": product.precio,
        "category_id": product.category_id,
        "categoria": product.categoria.nombre_categoria if product.categoria else None,
    }


# Consulta general
@router.get("/", response_model=List[ProductOut])
async def obtener_productos(db: Session = Depends(get_db)):
    productos = db.scalars(
        select(Product).options(joinedload(Product.categoria))
    ).all()
    return [_product_to_dict(p) for p in productos]


# Consulta específica
@router.get("/{id}", response_model=ProductOut)
async def obtener_producto(id: int, db: Session = Depends(get_db)):
    producto = db.get(Product, id)

    if not producto:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return _product_to_dict(producto)


# Crear producto
@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def crear_producto(new_product: ProductCreate, db: Session = Depends(get_db)):
    categoria = db.get(Category, new_product.category_id)

    if not categoria:
        raise HTTPException(
            status_code=400,
            detail="La categoría no existe"
        )

    nuevo_producto = Product(**new_product.model_dump())
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)

    return _product_to_dict(nuevo_producto)


# Actualizar producto
@router.put("/{id}", response_model=ProductOut)
async def actualizar_producto(id: int, producto: ProductUpdate, db: Session = Depends(get_db)):
    producto_db = db.get(Product, id)

    if not producto_db:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    update_data = producto.model_dump(exclude_unset=True)

    if "category_id" in update_data:
        categoria = db.get(Category, update_data["category_id"])
        if not categoria:
            raise HTTPException(
                status_code=400,
                detail="La categoría no existe"
            )

    for key, value in update_data.items():
        setattr(producto_db, key, value)

    db.commit()
    db.refresh(producto_db)
    return _product_to_dict(producto_db)


# Eliminar producto
@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    producto_db = db.get(Product, producto_id)

    if not producto_db:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    db.delete(producto_db)
    db.commit()