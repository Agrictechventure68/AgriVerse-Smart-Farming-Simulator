import random
from datetime import datetime

def generate_report():
    yields = random.randint(70, 100)
    soil_quality = random.choice(["Excellent", "Good", "Moderate"])
    livestock_health = random.choice(["Stable", "Improving", "Needs Attention"])

    return {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "farm_yield_index": f"{yields}%",
        "soil_quality": soil_quality,
        "livestock_health": livestock_health,
        "recommendation": "Continue balanced resource management for sustained growth."
    }
