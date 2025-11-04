def simulate_growth(crop, days, water, sunlight):
    growth_stage = "Seedling"
    if days > 30: growth_stage = "Vegetative"
    if days > 60: growth_stage = "Flowering"
    if days > 90: growth_stage = "Harvest"

    yield_estimate = (days * water * sunlight) / 10000
    return {"stage": growth_stage, "yield_estimate": round(yield_estimate, 2)}