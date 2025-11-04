def calculate_eco_points(water_saved, organic_used, pest_controlled):
    base = water_saved * 0.5 + organic_used * 2 + pest_controlled * 1.5
    return round(base, 2)