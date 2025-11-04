from models.weather_engine import generate_weather

def get_environment_state():
    return generate_weather()