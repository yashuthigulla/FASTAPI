 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, engine
import db_models
from models import Product

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"] 
)

db_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return {"message": "Welcome to FastAPI!"}


@app.post("/products")
def add_product(product: Product):
    db = SessionLocal()

    new_product = db_models.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    db.close()
    return new_product


@app.get("/products")
def get_all_products():
    db = SessionLocal()

    products = db.query(db_models.Product).all()

    db.close()
    return products


@app.get("/products/{id}")
def get_product_by_id(id: int):
    db = SessionLocal()

    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()

    db.close()

    if product:
        return product

    return {"message": "Product not found"}


@app.put("/products/{id}")
def update_product(id: int, product: Product):
    db = SessionLocal()

    existing_product = db.query(db_models.Product).filter(db_models.Product.id == id).first()

    if existing_product:
        existing_product.name = product.name
        existing_product.price = product.price
        existing_product.description = product.description
        existing_product.quantity = product.quantity

        db.commit()
        db.refresh(existing_product)
        db.close()

        return existing_product

    db.close()
    return {"message": "Product not found"}


@app.delete("/products/{id}")
def delete_product(id: int):
    db = SessionLocal()

    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()

    if product:
        db.delete(product)
        db.commit()
        db.close()
        return {"message": "Product deleted successfully"}

    db.close()
    return {"message": "Product not found"}