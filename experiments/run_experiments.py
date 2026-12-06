import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sacrebleu.metrics import CHRF
from src.dataset import load_parallel_csv
from src.glossary import Glossary
from src.translator import OllamaTranslator
from src.evaluator import calculate_scores, glossary_compliance

DIRECTIONS = ["fr_ar", "ar_fr", "fr_en", "en_fr", "ar_en", "en_ar"]
LIMITS = {"general": 200, "technique": 50}   # mets 5 et 5 pour tester vite


def get_corpus(corpus_name, direction):
    if corpus_name == "general":
        path = ROOT / "data/corpus" / f"{direction}.csv"
        return load_parallel_csv(path).head(LIMITS["general"]) if path.exists() else None
    # Étape 1 : corpus technique construit en mémoire
    df = pd.read_csv(ROOT / "data/technical_sentences.csv", encoding="utf-8-sig")
    cols = {"fr": df["source_fr"], "ar": df["reference_ar"], "en": df["reference_en"]}
    src, tgt = direction.split("_")
    out = pd.DataFrame({"source": cols[src], "reference": cols[tgt]})
    return out.dropna().head(LIMITS["technique"]).reset_index(drop=True)


def mean(values):
    return round(sum(values) / len(values), 2) if values else ""


def run():
    glossary = Glossary(ROOT / "data/glossary.csv")
    translator = OllamaTranslator()
    summary, translations = [], []

    for corpus_name in ["general", "technique"]:
        for direction in DIRECTIONS:
            df = get_corpus(corpus_name, direction)
            if df is None:
                print(f"Fichier absent : {direction}")
                continue
            src_lang, tgt_lang = direction.split("_")

            refs, base, guided = [], [], []
            comp_base, comp_guided = [], []
            for i, row in df.iterrows():
                terms = glossary.find_terms(row["source"], src_lang, tgt_lang)
                b = translator.translate(row["source"], src_lang, tgt_lang, terms=[])
                g = translator.translate(row["source"], src_lang, tgt_lang, terms=terms)
                refs.append(row["reference"]); base.append(b); guided.append(g)

                if terms:
                    comp_base.append(glossary_compliance(terms, b, tgt_lang, glossary))
                    comp_guided.append(glossary_compliance(terms, g, tgt_lang, glossary))

                for mode, hyp in (("sans_glossaire", b), ("avec_glossaire", g)):
                    translations.append({
                        "corpus": corpus_name, "direction": direction,
                        "source": row["source"], "reference": row["reference"],
                        "mode": mode, "hypothesis": hyp,
                        "termes_detectes": len(terms)})
                print(f"{corpus_name} {direction}: {i + 1}/{len(df)}")

            n_terms = len(comp_base)
            summary.append({"corpus": corpus_name, "direction": direction,
                            "mode": "sans_glossaire", **calculate_scores(refs, base),
                            "respect_glossaire": mean(comp_base),
                            "phrases_avec_termes": n_terms})
            summary.append({"corpus": corpus_name, "direction": direction,
                            "mode": "avec_glossaire", **calculate_scores(refs, guided),
                            "respect_glossaire": mean(comp_guided),
                            "phrases_avec_termes": n_terms})

    # Sauvegarde des résultats (les anciens fichiers sont écrasés)
    res = pd.DataFrame(summary).round(2)
    res.to_csv(ROOT / "experiments/results.csv", index=False, encoding="utf-8-sig")
    trans = pd.DataFrame(translations)
    trans.to_csv(ROOT / "experiments/translations.csv", index=False, encoding="utf-8-sig")

    # Rapport Markdown
    cols = list(res.columns)
    lines = ["# Rapport d'évaluation", "",
             "| " + " | ".join(cols) + " |",
             "| " + " | ".join("---" for _ in cols) + " |"]
    for _, r in res.iterrows():
        lines.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    lines += ["", "## Analyse", "", "(À compléter avec tes commentaires.)"]
    (ROOT / "reports/evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")

    # Étape 3 : les 20 pires traductions vers l'arabe + explication du modèle
    ar = trans[(trans["mode"] == "avec_glossaire") &
               (trans["direction"].str.endswith("_ar"))].copy()
    chrf = CHRF()
    ar["score"] = [chrf.sentence_score(str(h), [str(r)]).score
                   for h, r in zip(ar["hypothesis"], ar["reference"])]
    rows = []
    for _, r in ar.sort_values("score").head(20).iterrows():
        s, t = r["direction"].split("_")
        rows.append({
            "source": r["source"], "reference": r["reference"],
            "hypothesis": r["hypothesis"], "error_type": "",
            "model_explanation": translator.explain_choices(
                str(r["source"]), str(r["hypothesis"]), s, t),
            "human_comment": "", "correction": ""})
    pd.DataFrame(rows).to_csv(ROOT / "experiments/analysis.csv",
                              index=False, encoding="utf-8-sig")
    print("Terminé : results.csv, translations.csv, analysis.csv et le rapport sont créés.")


if __name__ == "__main__":
    run()