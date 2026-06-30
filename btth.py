from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]
class Product(BaseModel):
    name: str
    price: float
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: Product):
    if product.name.strip() == "":
        raise HTTPException(status_code=400, detail="Product name cannot be empty")
    if product.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")
    new_id = len(products) + 1
    new_product = {"id": new_id, "name": product.name, "price": product.price}
    products.append(new_product)
    return new_product
@app.get("/products")
def get_products():
    return products
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for i in range(len(products)):
        if products[i]["id"] == product_id:
            products.pop(i)
            return {"message": "Delete successfully"}
    raise HTTPException(status_code=404, detail="Product not found")