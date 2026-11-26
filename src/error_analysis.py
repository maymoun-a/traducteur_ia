import pandas as pd
from pathlib import Path

COLUMNS = [
    "source", "reference", "hypothesis", "error_type",
    "model_explanation", "human_comment", "correction"
]

def create_error_analysis_template(path="experiments/analysis.csv"):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(path, index=False, encoding="utf-8-sig")
    return path
