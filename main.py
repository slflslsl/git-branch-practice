# uvicorn main:app --reload
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "키보드", "price": 30000},
    {"id": 2, "name": "마우스", "price": 15000}
]


class Product(BaseModel):
    id: int
    name: str
    price: int


# 상품 등록
@app.post("/products")
def create_product(new_product: Product):

    for gizon_product in products:
        if gizon_product["id"] == new_product.id:
            return {"message": "이미 존재하는 상품 ID입니다."}

    products.append(new_product.model_dump())

    return {
        "message": "상품이 등록되었습니다.",
        "product": new_product
    }


# 상품 전체 조회
@app.get("/products")
def get_products():
    return products