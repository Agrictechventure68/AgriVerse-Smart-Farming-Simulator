from ai-core.reports.generator import generate_report

if _name_ == "_main_":
    report = generate_report()
    print("=== Agriverse Farm Summary ===")
    for key, value in report.items():
        print(f"{key.capitalize()}: {value}")
