from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import PakingModel


def create_parking(db: Session, slot_code: str, zone_name: str, max_weight: int):
    exit_parking = db.query(PakingModel).filter(PakingModel.slot_code == slot_code).first()

    if exit_parking:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vi tri do xe da co nguoi de"
        )
    
    new_parking = PakingModel(slot_code = slot_code, zone_name = zone_name, max_weight = max_weight)

    try:
        db.add(new_parking)
        db.commit()
        db.refresh(new_parking)
        return new_parking

    except Exception:
        db.rollback()
        raise

def show_parking(db: Session):
    sw_parking = db.query(PakingModel).all()

    try:
        return sw_parking

    except Exception:
        db.rollback()
        raise

def get_parking_slots(db: Session, id: int):
    filter_parking = db.query(PakingModel).filter(PakingModel.id == id).first()

    if filter_parking:
        return filter_parking
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Parking slot not found')