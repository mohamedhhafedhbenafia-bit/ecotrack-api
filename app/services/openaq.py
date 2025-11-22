import requests
from sqlalchemy.orm import Session
from ..models.indicator import Indicator
from ..models.zone import Zone

def fetch_openaq_city(city: str, db: Session):
    url = f"https://api.openaq.org/v2/latest?city={city}"
    response = requests.get(url).json()

    if "results" not in response:
        return {"status": "error", "message": "No data"}

    count = 0

    for item in response["results"]:
        zone = db.query(Zone).filter(Zone.name == item["location"]).first()
        if not zone:
            # si la zone n’existe pas, on peut l’ignorer ou la créer auto
            continue
        
        for m in item["measurements"]:
            indicator = Indicator(
                type=m["parameter"],
                value=m["value"],
                unit=m["unit"],
                timestamp=m["lastUpdated"],
                source="OpenAQ",
                metadata=item.get("location"),
                zone_id=zone.id
            )
            db.add(indicator)
            count += 1

    db.commit()
    return {"status": "success", "inserted": count}
