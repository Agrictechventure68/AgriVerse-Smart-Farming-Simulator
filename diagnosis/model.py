import json

def diagnose(symptom):
    with open("dataset/disease_cases.json") as f:
        data = json.load(f)
    matches = [case for case in data if symptom.lower() in case["symptom"].lower()]
    return matches or [{"message": "No disease match found, check manually."}]