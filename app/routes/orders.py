from sqlalchemy.orm import joinedload
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.schemas.order import OrderCreate
from app.database import get_db
from app.services.email_service import send_order_email

from app.models.order import Order
from app.models.product import Product
from app.logging_config import logger

router = APIRouter()


@router.post("/")
def create_order(
    order: OrderCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.id == order.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if not product.is_active:
        raise HTTPException(
            status_code=400,
            detail="Product is inactive"
        )

    if order.quantity > product.stock:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    total_amount = product.price * order.quantity

    new_order = Order(
        customer_id=1,
        total_amount=total_amount
    )

    product.stock -= order.quantity

    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    
    logger.info("New order created")
    
    background_tasks.add_task(
        send_order_email,
        "customer@example.com"
    )

    return {
        "message": "Order created successfully",
        "order_id": new_order.id,
        "total_amount": total_amount
    }


@router.get("/")
def get_orders(
    db: Session = Depends(get_db)
):
    orders = db.query(Order).options(
        joinedload(Order.customer),
        joinedload(Order.shipments)
    ).all()
    return orders

@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    return order