from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PickRecordBase(BaseModel):
    container_id: str
    shipment_number: Optional[str]
    product_name: Optional[str]
    pick_location: Optional[str]
    pick_user: Optional[str]
    picked_ts: Optional[datetime]
    title: Optional[str]

    class Config:
        orm_mode = True

