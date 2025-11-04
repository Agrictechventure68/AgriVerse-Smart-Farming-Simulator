import json
from pathlib import Path
import pandas as pd

EXPORT_DIR = Path("ai-core/reports/exports")

def load_reports():
    data = []
    for file in EXPORT_DIR.glob("*.json"):
        with open(file) as f:
            record = json.load(f)
            data.append(record)
    return pd.DataFrame(data) if data else pd.DataFrame()