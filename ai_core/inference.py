from ai-core.model import load_model

def get_smart_recommendation(crop):
    model_data = load_model()
    crop_data = model_data.get(crop, {"success": 0, "fail": 0})

    total = crop_data["success"] + crop_data["fail"]
    if total == 0:
        return f"No learning data yet for {crop}. Try training it with farm results."

    success_rate = crop_data["success"] / total
    if success_rate > 0.7:
        return f"{crop} has shown great yield performance. Continue similar patterns."
    elif success_rate > 0.4:
        return f"{crop} performance is moderate. Review irrigation and fertilizer use."
    else:
        return f"{crop} results are poor. Adjust weather or soil conditions before next cycle."