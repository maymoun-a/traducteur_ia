import pandas as pd
from pathlib import Path

REQUIRED_COLUMNS = {"source", "reference"}

def load_parallel_csv(path):
    """Charge un CSV contenant les colonnes source et reference."""
    path = Path(path)
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Colonnes manquantes dans {path}: {sorted(missing)}")
    df = df.dropna(subset=["source", "reference"])
    df["source"] = df["source"].astype(str).str.strip()
    df["reference"] = df["reference"].astype(str).str.strip()
    df = df[(df["source"] != "") & (df["reference"] != "")]
    return df.drop_duplicates().reset_index(drop=True)

def save_parallel_csv(rows, path):
    """rows : liste de dictionnaires source/reference."""
    pd.DataFrame(rows, columns=["source", "reference"]).to_csv(
        path, index=False, encoding="utf-8-sig"
    )
