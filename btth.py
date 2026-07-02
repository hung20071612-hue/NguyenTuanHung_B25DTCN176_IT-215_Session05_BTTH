from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class ProductCreate(BaseModel):
    name: str
    price: float

@app.post("/products", status_code=201)
def create_product(product: ProductCreate):
    if product.name == "":
        return {
            "detail": "name không được rỗng"
        }
    if product.price <= 0:
        return {
            "detail": "price phải lớn hơn 0"
        }
    new_id = len(products) + 1
    new_product = {
        "id": new_id,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)
    return {
        "message": "Thêm sản phẩm thành công",
        "data": new_product
    }

@app.get("/products")
def get_products():
    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products
    }

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    product_found = None
    for p in products:
        if p["id"] == product_id:
            product_found = p
    if product_found is None:
        return {
            "detail": "Product not found"
        }
    products.remove(product_found)
    return {
        "message": "Xóa sản phẩm thành công",
        "data": product_found
    }