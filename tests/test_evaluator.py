from src.evaluator import calculate_scores

def test_scores_are_non_negative():
    scores = calculate_scores(["hello world"], ["hello world"])
    assert scores["BLEU"] >= 0
    assert scores["chrF"] >= 0
