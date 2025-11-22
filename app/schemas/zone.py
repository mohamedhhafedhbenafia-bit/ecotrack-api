from pydantic import BaseModel


class ZoneBase(BaseModel):
    name: str
    city: str
    country: str
    latitude: float | None = None
    longitude: float | None = None


class ZoneCreate(ZoneBase):
    pass


class ZoneOut(ZoneBase):
    id: int

    class Config:
        from_attributes = True
