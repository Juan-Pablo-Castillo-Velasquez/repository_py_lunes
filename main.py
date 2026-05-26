#1. Importar fast api
from fastapi import FastAPI
from api.v1.api import api_router
from database import engine, Base
import models

# Crear tablas al iniciar la aplicación
Base.metadata.create_all(bind=engine)

#2. Crear instancia de fastapi
app =FastAPI(
    title="Mi primera API FAST API",
    description="Primera API con fast API descripción",
    version="1.0.0",
    
)

# Conexión de todas las rutas bajo el prefijo /api/v1
app.include_router(api_router, prefix="/api/v1")

#3. Definir un endpoint en la ruta raiz
