from sacrebleu.metrics import BLEU, CHRF

def calculate_scores(references, hypotheses):
    if len(references) != len(hypotheses):
        raise ValueError("Le nombre de références et d'hypothèses doit être identique.")
    if not references:
        raise ValueError("Le corpus d'évaluation est vide.")
    bleu = BLEU().corpus_score(hypotheses, [references]).score
    chrf = CHRF().corpus_score(hypotheses, [references]).score
    return {"BLEU": bleu, "chrF": chrf}

def glossary_compliance(expected_terms, translated_text, target_lang, glossary):
    """Mesure simple : proportion des équivalents attendus retrouvés.

    Pour une évaluation rigoureuse, faire valider les correspondances et
    gérer les variantes orthographiques avant de comparer les langues.
    """
    if not expected_terms:
        return None
    normalized_output = glossary.normalize(translated_text, target_lang)
    correct = 0
    for term in expected_terms:
        expected = glossary.normalize(term["target"], target_lang)
        if expected and expected in normalized_output:
            correct += 1
    return 100.0 * correct / len(expected_terms)
