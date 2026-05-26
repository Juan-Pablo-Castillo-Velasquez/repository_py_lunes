from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    nombre_categoria = Column(String(100), nullable=False)
    productos = relationship(
        "Product",
        back_populates="categoria",
        cascade="all, delete-orphan"
    )


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(70), nullable=False)
    stock = Column(Integer, nullable=False)
    precio = Column(Float, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)

    categoria = relationship("Category", back_populates="productos")
