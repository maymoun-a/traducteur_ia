import ollama
from config.settings import MODEL_NAME
from src.prompts import build_translation_prompt, build_explanation_prompt

class OllamaTranslator:
    def __init__(self, model=MODEL_NAME):
        self.model = model

    def _generate(self, prompt):
        response = ollama.generate(
            model=self.model,
            prompt=prompt,
            options={"temperature": 0}
        )
        return response["response"].strip()

    def translate(self, text, source_lang, target_lang, terms=None, explain=False):
        prompt = build_translation_prompt(text, source_lang, target_lang, terms or [])
        return self._generate(prompt)

    def explain_choices(self, text, translation, source_lang, target_lang, terms=None):
        prompt = build_explanation_prompt(
            text, translation, source_lang, target_lang, terms or []
        )
        return self._generate(prompt)
