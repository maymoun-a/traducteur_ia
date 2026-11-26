from src.glossary import Glossary

def test_find_french_term():
    glossary = Glossary("data/glossary.csv")
    found = glossary.find_terms(
        "L'intelligence artificielle progresse.", "fr", "en"
    )
    assert any(x["target"] == "Artificial intelligence" for x in found)
