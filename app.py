from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
import requests
from .import models
from .database import engine, SessionLocal

app = FastAPI(title="Winter Health & AQI Guardian API")

models.Base.metadata.create_all(bind=engine)
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

class UserAlert(BaseModel):
    name:str
    city:str

subscribers=[]

@app.get("/")
def home():
    return {"message": "Winter Health Guardian API is Live!"}

@app.get("/health-alert/{city}")
def get_health_alert(city: str):
    # 1. शहर के नाम से Latitude और Longitude निकालना
    geo_host = ".".join(["geocoding-api", "open-meteo", "com"])
    geo_url = f"https://{geo_host}/v1/search?name={city}&count=1&language=en&format=json"
    geo_res = requests.get(geo_url).json()

    if "results" not in geo_res:
        raise HTTPException(status_code=404, detail="City not found")

    location = geo_res["results"][0]
    lat = location["latitude"]
    lon = location["longitude"]
    city_name = location["name"]

    # 2. लाइव तापमान और AQI निकालना
    w_host = ".".join(["api", "open-meteo", "com"])
    weather_url = f"https://{w_host}/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    a_host = ".".join(["air-quality-api", "open-meteo", "com"])
    aqi_url = f"https://{a_host}/v1/air-quality?latitude={lat}&longitude={lon}&current=us_aqi"

    temp = requests.get(weather_url).json()["current_weather"]["temperature"]
    aqi = requests.get(aqi_url).json()["current"]["us_aqi"]

    # 3. सर्दियों के लिए स्मार्ट स्वास्थ्य सलाह (Alert Logic)
    advice = []
    if temp < 12:
        advice.append("Cold Wave Alert: Wear warm thermal layers and stay hydrated.")
    elif temp < 20:
        advice.append("Chilly Weather: Carry a light jacket, especially in the evening.")
    else:
        advice.append("Pleasant Temperature: Safe for outdoor activities.")

    if aqi > 150:
        advice.append("Poor Air Quality: Wear an N95 mask outdoors and avoid morning jogs.")
    elif aqi > 100:
        advice.append("Moderate AQI: Sensitive individuals should limit prolonged outdoor exertion.")
    else:
        advice.append("Good Air Quality: Breathe easy!")

    return {
        "city": city_name,
        "temperature_celsius": temp,
        "us_aqi": aqi,
        "winter_health_advice": advice
    }

@app.post("/subscribe")
def create_subscribers(user:UserAlert, db:Session=Depends(get_db)):
    new_user=models.Subscriber(name=user.name, city=user.city)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return{
        "message":"Saved in Database!", "user":new_user
    }

@app.get("/subscribers")
def get_subscribers(db:Session=Depends(get_db)):
    all_users=db.query(models.Subscriber).all()
    return{
        "total_subscribers":len(all_users),
        "subscribers":all_users
    }

@app.get("/my-alert/{user_id}")
def get_user_alert(user_id:int, db:Session=Depends(get_db)):
    user=db.query(models.Subscriber).filter(models.Subscriber.id==user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    weather_report=get_health_alert(user.city)
    return{
        "subscriber_name":user.name,
        "alert_details":weather_report
    }


    