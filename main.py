from fastapi import FastAPI

app = FastAPI()

# Dummy weather data
weather_data = {
    "pune": {"temperature": 28, "condition": "Sunny"},
    "mumbai": {"temperature": 30, "condition": "Humid"},
    "delhi": {"temperature": 35, "condition": "Hot"},
    "bangalore": {"temperature": 25, "condition": "Cloudy"},
    "nagpur": {"temperature": 33, "condition": "Dry Heat"}
}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Weather API "}

@app.get("/weather/{city}")
def get_weather(city: str):
    city = city.lower()
    if city in weather_data:
        return {"city": city, "data": weather_data[city]}
    else:
        return {"error": "City not found "}
