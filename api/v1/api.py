from fastapi import APIRouter
from api.v1.endpoints import products
from api.v1.endpoints import Category

api_router=APIRouter()
api_router.include_router(products.router, prefix="/products", tags=["Productos"])
api_router.include_router(Category.router, prefix="/category", tags=["Category"])