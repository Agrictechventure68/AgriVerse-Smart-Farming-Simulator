import random

def get_farming_advice(crop, weather, soil):
    tips = [
        f"Ensure proper irrigation for {crop} under {weather} conditions.",
        f"Apply organic fertilizer suited for {soil} soil type.",
        f"Monitor for pest activity — {crop} can be sensitive this season."
    ]
    return random.choice(tips)