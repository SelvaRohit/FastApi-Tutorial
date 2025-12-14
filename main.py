from fastapi import FastAPI
from models import Product
#  uvicorn main:app --reload
app=FastAPI()

@app.get('/')
def greet():
    return "Welcome!!!"
products=[
    Product(id=1,name='Phone', description="Iphone 17 Pro Max", price=1000,quantity=50)
]

@app.get('/products')
def get_products():
    return products

@app.get('/product/{id}')
def get_product(id:int):
    for product in products:
        print(f"pro: {id},{product.id}")
        if id == product.id:
            return product
    return "Product not found"

@app.post('/add_product')
def add_product(product: Product):
    products.append(product)
    return product

@app.put('/product')
def update_product(id: int,product: Product):
    for i in range(len(products)):
        if id==product.id:
            products[i]=product
            return "Product added successfully"
    return "Product not found"

@app.delete('/product')
def delete_product(id: int):
    for i in range(len(products)):
        if id==products[i].id:
            del products[i]
            return "Product deleted successfully"
    return "Product not found"