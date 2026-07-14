from fastapi import FastAPI

from app.routers import users
from app.routers import products
from app.routers import orders
from app.routers import category


app = FastAPI()


app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(category.router)