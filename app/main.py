from fastapi import FastAPI
from app.database import Base, engine
from app.models.customer import Customer
from app.models.order import Order
from app.models.product import Product
from app.models.shipment import Shipment
from app.models.user import User
from fastapi.middleware.cors import CORSMiddleware

from app.routes import (
    auth,
    products,
    orders,
    shipment,
    customer
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "API Working"}

app.include_router(
    auth.router,
    prefix="/api/v1/auth",
    tags=["Authentication"]
)

app.include_router(
    products.router,
    prefix="/api/v1/products",
    tags=["Products"]
)

app.include_router(
    orders.router,
    prefix="/api/v1/orders",
    tags=["Orders"]
)

app.include_router(
    shipment.router,
    prefix="/api/v1/shipments",
    tags=["Shipments"]
)

app.include_router(
    customer.router,
    prefix="/api/v1/customers",
    tags=["Customers"]
)