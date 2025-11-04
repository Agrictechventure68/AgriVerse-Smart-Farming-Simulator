from ai-core.model import update_pattern

def train_from_feedback(crop, outcome):
    """
    outcome = "success" or "fail"
    """
    update_pattern(crop, outcome)
    print(f"🧠 Learning updated for {crop}: {outcome}")