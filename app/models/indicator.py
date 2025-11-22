from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from ..database import Base





class Indicator(Base):
    __tablename__ = "indicators"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, nullable=False)          # ex: "OpenAQ"
    type = Column(String, nullable=False)            # ex: "pm25", "co2", "waste"
    value = Column(Float, nullable=False)
    unit = Column(String, nullable=True)             # ex: "µg/m3", "kg", "kWh"
    timestamp = Column(DateTime, nullable=False)
    extra_metadata = Column("metadata", String, nullable=True)  # infos supplémentaires

    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=False)
    zone = relationship("Zone", back_populates="indicators")

