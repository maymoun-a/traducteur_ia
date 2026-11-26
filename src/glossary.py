import csv
import re
import unicodedata
from pathlib import Path

class Glossary:
    def __init__(self, csv_path):
        self.csv_path = Path(csv_path)
        self.entries = self._load()

    def _load(self):
        if not self.csv_path.exists():
            raise FileNotFoundError(f"Glossaire introuvable : {self.csv_path}")
        with self.csv_path.open("r", encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))

    @staticmethod
    def normalize(text, lang):
        text = unicodedata.normalize("NFC", str(text)).casefold()
        if lang == "ar":
            # Normalisation légère : ne supprime pas les lettres ni les mots.
            text = re.sub(r"[ًٌٍَُِّْـ]", "", text)
            text = text.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
            text = text.replace("ى", "ي")
        return text

    def find_terms(self, text, source_lang, target_lang):
        """Retourne uniquement les termes du glossaire présents dans le texte.

        La recherche initiale porte sur les formes exactes du glossaire.
        Les variantes grammaticales devront être ajoutées et évaluées séparément.
        """
        normalized_text = self.normalize(text, source_lang)
        source_col, target_col = source_lang, target_lang
        found = []
        candidates = []
        for row in self.entries:
            source_term = (row.get(source_col) or "").strip()
            target_term = (row.get(target_col) or "").strip()
            if source_term and target_term:
                candidates.append((source_term, target_term))
        # Les termes les plus longs passent en premier pour éviter les sous-correspondances.
        candidates.sort(key=lambda pair: len(pair[0]), reverse=True)
        occupied = []
        for source_term, target_term in candidates:
            needle = self.normalize(source_term, source_lang)
            if not needle:
                continue
            start = 0
            while True:
                index = normalized_text.find(needle, start)
                if index < 0:
                    break
                end = index + len(needle)
                if not any(index < b and end > a for a, b in occupied):
                    found.append({"source": source_term, "target": target_term})
                    occupied.append((index, end))
                    break
                start = index + 1
        return found
