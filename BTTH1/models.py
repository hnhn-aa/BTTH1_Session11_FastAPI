from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class PakingModel(Base):
    __tablename__ = 'parking_slots'

    id = Column(Integer, primary_key=True)
    slot_code = Column(String(50), unique=True, nullable=False)
    zone_name = Column(String(50), nullable=False)
    max_weight = Column(Integer, nullable=False)
    is_available = Column(Boolean(1), default=1)