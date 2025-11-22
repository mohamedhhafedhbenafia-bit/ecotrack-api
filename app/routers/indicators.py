from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.indicator import Indicator
from ..models.zone import Zone
from ..schemas.indicator import IndicatorCreate, IndicatorOut
from ..services.openaq import fetch_openaq_city
from ..services.open_meteo import fetch_weather
def sync_weather(latitude: float, longitude: float, zone_id: int, db: Session = Depends(get_db)):
    return fetch_weather(latitude, longitude, zone_id, db)





router = APIRouter(
    prefix="/indicators",
    tags=["indicators"],
)


@router.post("/", response_model=IndicatorOut)
def create_indicator(indicator: IndicatorCreate, db: Session = Depends(get_db)):
    # Vérifier que la zone existe
    zone = db.query(Zone).get(indicator.zone_id)
    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")

    new_indicator = Indicator(**indicator.dict())
    db.add(new_indicator)
    db.commit()
    db.refresh(new_indicator)
    return new_indicator


@router.get("/", response_model=List[IndicatorOut])
def list_indicators(
    zone_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    query = db.query(Indicator)
    if zone_id is not None:
        query = query.filter(Indicator.zone_id == zone_id)
    return query.all()


@router.post("/sync/openaq")
def sync_openaq(city: str, db: Session = Depends(get_db)):
    return fetch_openaq_city(city, db)

