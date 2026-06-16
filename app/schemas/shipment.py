from pydantic import BaseModel

class ShipmentCreate(BaseModel):
    order_id: int
    status: str