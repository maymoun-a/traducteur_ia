import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.dataset import load_parallel_csv
from src.glossary import Glossary
from src.translator import OllamaTranslator
from src.evaluator import calculate_scores, glossary_compliance

DIRECTIONS = ["fr_ar", "ar_fr", "fr_en", "en_fr", "ar_en", "en_ar"]

def run():
    glossary = Glossary(ROOT / "data/glossary.csv")
    translator = OllamaTranslator()
    all_results = []

    for direction in DIRECTIONS:
        path = ROOT / "data/corpus" / f"{direction}.csv"
        if not path.exists():
            print(f"Fichier absent, direction ignorée : {path}")
            continue
        source_lang, target_lang = direction.split("_")
        df = load_parallel_csv(path).head(200)
        if len(df) < 200:
            print(f"Attention : {direction} contient seulement {len(df)} paires.")

        references, baseline, guided = [], [], []
        compliance_values = []
        for i, row in df.iterrows():
            source_text = row["source"]
            reference = row["reference"]
            terms = glossary.find_terms(source_text, source_lang, target_lang)

            baseline_text = translator.translate(
                source_text, source_lang, target_lang, terms=[]
            )
            guided_text = translator.translate(
                source_text, source_lang, target_lang, terms=terms
            )
            references.append(reference)
            baseline.append(baseline_text)
            guided.append(guided_text)

            if terms:
                compliance_values.append(
                    glossary_compliance(terms, guided_text, target_lang, glossary)
                )

            all_results.append({
                "direction": direction, "source": source_text,
                "reference": reference, "mode": "sans_glossaire",
                "hypothesis": baseline_text
            })
            all_results.append({
                "direction": direction, "source": source_text,
                "reference": reference, "mode": "avec_glossaire",
                "hypothesis": guided_text
            })
            print(f"{direction}: phrase {i + 1}/{len(df)}")

        score_a = calculate_scores(references, baseline)
        score_b = calculate_scores(references, guided)
        all_results_summary = [
            {"direction": direction, "mode": "sans_glossaire",
             **score_a, "respect_glossaire": ""},
            {"direction": direction, "mode": "avec_glossaire",
             **score_b,
             "respect_glossaire": (
                 sum(compliance_values) / len(compliance_values)
                 if compliance_values else ""
             )}
        ]
        pd.DataFrame(all_results_summary).to_csv(
            ROOT / "experiments/results.csv", mode="a",
            header=not (ROOT / "experiments/results.csv").exists(),
            index=False, encoding="utf-8-sig"
        )

    pd.DataFrame(all_results).to_csv(
        ROOT / "experiments/translations.csv", index=False, encoding="utf-8-sig"
    )

if __name__ == "__main__":
    run()
