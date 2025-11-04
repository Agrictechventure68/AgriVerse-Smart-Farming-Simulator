import json
import random
from pathlib import Path

# Load responses from JSON file only once
RESPONSES_PATH = Path("ai_core/advisor/responses.json")

with open(RESPONSES_PATH, "r", encoding="utf-8") as f:
    responses = json.load(f)

def get_advice(category: str) -> str:
    """
    Provides a random farming advice based on the requested category.
    """
    category = category.lower().strip()
    
    if category in responses:
        return random.choice(responses[category])
    else:
        return "I'm not sure about that yet. Try asking about crops, soil, livestock, or weather."

# Optional: allow running this file directly for testing
if __name__ == "__main__":
    print("🌾 Smart Farming Advisor is ready!")
    while True:
        query = input("Ask about (crop/soil/weather/livestock/general) or 'quit': ").lower()
        if query == "quit":
            break
        print(get_advice(query))
