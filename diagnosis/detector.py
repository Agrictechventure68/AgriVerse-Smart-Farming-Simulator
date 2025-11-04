from diagnosis.model import diagnose

def run_diagnosis():
    symptom = input("Describe the crop symptom: ")
    results = diagnose(symptom)
    for r in results:
        print(f"Possible issue: {r.get('disease', 'Unknown')} in {r.get('crop', 'N/A')} crop.")