from app.database import Base
from sqlalchemy import DateTime, String, Float
from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    ForeignKey
)
from sqlalchemy.orm import relationship

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id"),
        index=True
    )

    customer = relationship(
        "Customer",
        back_populates="orders"
    )
    
    shipments = relationship(
        "Shipment",
        back_populates="order"
    )

    order_date = Column(
        DateTime,
        default=datetime.utcnow
    )
    
    status = Column(
        String,
        default="pending"
    )
    
    total_amount = Column(
        Float,
        default=0
    )