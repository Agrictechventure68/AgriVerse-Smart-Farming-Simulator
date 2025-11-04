from farm.farm_manager import run_farm_cycle
from hud.score_display import show_score
from components.player import Player
from models.eco_points_calculator import calculate_eco_points
from ai-core.trainer import train_from_feedback
from ai-core.inference import get_smart_recommendation

# Example training feedback from previous runs
train_from_feedback("Ugu", "success")
train_from_feedback("Maize", "fail")

# Get AI-based insight
smart_tip = get_smart_recommendation("Ugu")
print(f"🤖 AI Insight: {smart_tip}")

def main():
    print("🌍 Welcome to AgriVerse Simulation!")
    player = Player("Bright Doro")

    run_farm_cycle("Ugu")
    eco_points = calculate_eco_points(10, 5, 3)
    player.add_points(eco_points)

    show_score(player.eco_points)
from ai-core.advisor.advisor import get_advice
from ai-core.reports.generator import generate_report
from ai-core.reports.summary import compile_summary

# Simulate a farm scenario
symptoms = "Brown spots on Ugu leaves"
report = generate_report("Ugu", symptoms)
advice = get_advice("fertilizer")
summary = compile_summary("Ugu")

print("🩺 Diagnosis Report:", report)
print("💬 Advisor Tip:", advice)
print("📊 Summary Insight:", summary)

if _name_ == "_main_":
    main()