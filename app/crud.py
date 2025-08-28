from sqlalchemy.orm import Session
from . import models

def get_picks_by_tote(db: Session, container_id: str):
    return db.query(models.PickRecord).filter(models.PickRecord.container_id == container_id).all()

def insert_records(db: Session, records: list[models.PickRecord]):
    db.bulk_save_objects(records)
    db.commit()

