from models.crop_growth_simulator import simulate_growth
from models.weather_engine import generate_weather

def run_farm_cycle(crop):
    weather = generate_weather()
    growth = simulate_growth(crop, 45, 250, 80)
    print(f"Weather: {weather}")
    print(f"Crop Growth: {growth}")