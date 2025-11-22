import requests
from sqlalchemy.orm import Session
from ..models.indicator import Indicator

def fetch_weather(latitude: float, longitude: float, zone_id: int, db: Session):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    response = requests.get(url).json()

    if "current_weather" not in response:
        return {"status": "error", "message": "No weather data"}

    data = response["current_weather"]

    # Température
    temp = Indicator(
        type="temperature",
        value=data["temperature"],
        unit="°C",
        timestamp=data["time"],
        source="Open-Meteo",
        metadata="Température actuelle",
        zone_id=zone_id
    )
    db.add(temp)

    # Vitesse du vent
    wind = Indicator(
        type="wind",
        value=data["windspeed"],
        unit="km/h",
        timestamp=data["time"],
        source="Open-Meteo",
        metadata="Vitesse du vent",
        zone_id=zone_id
    )
    db.add(wind)

    db.commit()

    return {"status": "success", "added": 2}
