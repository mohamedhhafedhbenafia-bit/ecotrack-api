from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from pydantic import BaseModel
from datetime import datetime
from pydantic import BaseModel
from datetime import datetime

class IndicatorBase(BaseModel):
    type: str
    value: float
    unit: str | None = None
    timestamp: datetime
    source: str | None = None
    metadata: str | None = None
    zone_id: int

class IndicatorCreate(IndicatorBase):
    pass

class IndicatorOut(IndicatorBase):
    id: int
    
    class Config:
        from_attributes = True

class IndicatorBase(BaseModel):
    type: str
    value: float
    unit: str | None = None
    timestamp: datetime
    source: str | None = None
    metadata: str | None = None
    zone_id: int

class IndicatorCreate(IndicatorBase):
    pass

class IndicatorOut(IndicatorBase):
    id: int
    
    class Config:
        from_attributes = True


class IndicatorBase(BaseModel):
    type: str          # ex : "PM2.5", "CO2", etc.
    value: float
    unit: Optional[str] = None
    measured_at: datetime


class IndicatorCreate(IndicatorBase):
    zone_id: int


class IndicatorOut(IndicatorBase):
    id: int
    zone_id: int

    class Config:
        from_attributes = True
