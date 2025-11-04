import random

def generate_weather():
    conditions = ["Sunny", "Rainy", "Cloudy", "Windy", "Stormy"]
    temp = random.uniform(20, 35)
    humidity = random.randint(40, 90)
    return {"condition": random.choice(conditions), "temp": round(temp, 1), "humidity": humidity}