import json
from pathlib import Path

MODEL_FILE = Path("ai-core/learned_patterns.json")

def load_model():
    """Load existing learned data."""
    if MODEL_FILE.exists():
        with open(MODEL_FILE) as f:
            return json.load(f)
    return {}

def save_model(model_data):
    """Persist learned patterns."""
    with open(MODEL_FILE, "w") as f:
        json.dump(model_data, f, indent=2)

def update_pattern(crop, result):
    """Update learned patterns based on results."""
    data = load_model()
    crop_stats = data.get(crop, {"success": 0, "fail": 0})

    if result == "success":
        crop_stats["success"] += 1
    else:
        crop_stats["fail"] += 1

    data[crop] = crop_stats
    save_model(data)