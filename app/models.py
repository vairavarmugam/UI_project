from sqlalchemy import Column, Integer, String, DateTime, JSON
from .database import Base

class PickRecord(Base):
    __tablename__ = "pick_records"

    id = Column(Integer, primary_key=True, index=True)
    container_id = Column(String(100), index=True)
    shipment_number = Column(String(100))
    product_name = Column(String(255))
    pick_location = Column(String(100))
    pick_user = Column(String(100))
    picked_ts = Column(DateTime)
    title = Column(String(255))
    other = Column(JSON)  # store unmapped fields

