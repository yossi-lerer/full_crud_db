from fastapi import FastAPI
from pydantic import BaseModel
from dal import mydb, add_product, get_all_product, get_product_by_id, delete_product, update_product

app = FastAPI()

class Product(BaseModel):
    name: str
    description: str
    price: float
    quantity: int
    category: str

@app.get("/products")
def get_products():
    return get_all_product(mydb())

@app.get("/products/{id}")
def get_products_id(id):
    return get_product_by_id(mydb(), id)

@app.post("/products")
def create_product(product: Product):
    add_product(mydb(), product.name, product.description, product.price, product.quantity, product.category)
    return product

@app.put("/products/{id}")
def update_product_by_id(field, equal, id):
    update_product(mydb(), field, equal, id)
    return {"msg": "success"}

@app.delete("/products/{id}")
def delete_product_by_id(id):
    delete_product(mydb(), id)
    return {"msg": "success"}