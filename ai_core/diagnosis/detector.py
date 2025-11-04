import json
from pathlib import Path
from ai-core.diagnosis.utils import clean_text

DATASET_FILE = Path("ai-core/diagnosis/dataset/samples.json")

def load_dataset():
    """Load pest/disease reference dataset."""
    if DATASET_FILE.exists():
        with open(DATASET_FILE) as f:
            return json.load(f)
    return {}

def detect_issue(symptom_text):
    """
    Matches crop issues to possible pest/disease using simple pattern reasoning.
    """
    data = load_dataset()
    symptom_text = clean_text(symptom_text)

    for issue, info in data.items():
        for keyword in info["keywords"]:
            if keyword.lower() in symptom_text:
                return {
                    "issue": issue,
                    "likely_cause": info["cause"],
                    "recommendation": info["solution"]
                }
    return {"issue": "Unknown", "recommendation": "No match found. Seek expert review."}