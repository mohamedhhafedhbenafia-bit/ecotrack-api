from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.zone import Zone
from ..schemas.zone import ZoneCreate, ZoneOut

router = APIRouter(
    prefix="/zones",
    tags=["zones"],
)


@router.post("/", response_model=ZoneOut)
def create_zone(zone: ZoneCreate, db: Session = Depends(get_db)):
    new_zone = Zone(**zone.dict())
    db.add(new_zone)
    db.commit()
    db.refresh(new_zone)
    return new_zone


@router.get("/", response_model=List[ZoneOut])
def list_zones(db: Session = Depends(get_db)):
    return db.query(Zone).all()


@router.get("/{zone_id}", response_model=ZoneOut)
def get_zone(zone_id: int, db: Session = Depends(get_db)):
    zone = db.query(Zone).get(zone_id)
    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")
    return zone
