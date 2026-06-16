from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi import BackgroundTasks
from app.services.email_service import send_shipment_email

from app.database import get_db
from app.models.shipment import Shipment
from app.schemas.shipment import ShipmentCreate
from app.utils.roles import admin_required

router = APIRouter()

@router.post("/")
def create_shipment(
    shipment: ShipmentCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    new_shipment = Shipment(
        order_id=shipment.order_id,
        status=shipment.status
    )

    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    
    background_tasks.add_task(
        send_shipment_email,
        "customer@example.com"
    )

    return new_shipment

@router.put("/{shipment_id}")
def update_shipment(
    shipment_id: int,
    user=Depends(admin_required)
):
    return {
        "message": "Shipment updated successfully",
        "shipment_id": shipment_id
    }
    
@router.get("/{shipment_id}")
def get_shipment(shipment_id: int, db: Session = Depends(get_db)):
    shipment = db.query(Shipment).filter(
        Shipment.id == shipment_id
    ).first()

    if not shipment:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    return shipment    