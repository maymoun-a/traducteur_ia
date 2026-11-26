LANGUAGE_NAMES = {"fr": "français", "ar": "arabe", "en": "anglais"}

def build_translation_prompt(text, source_lang, target_lang, terms=None):
    source_name = LANGUAGE_NAMES[source_lang]
    target_name = LANGUAGE_NAMES[target_lang]
    prompt = (
        "Tu es un traducteur professionnel spécialisé dans les textes techniques.\n"
        f"Traduis le texte du {source_name} vers le {target_name}.\n"
        "Conserve le sens, le registre et les informations du texte.\n"
        "Retourne uniquement la traduction, sans commentaire.\n"
    )
    if terms:
        prompt += "\nGlossaire obligatoire :\n"
        for term in terms:
            prompt += f"- {term['source']} = {term['target']}\n"
        prompt += "Utilise exactement les équivalents indiqués lorsque ces termes apparaissent.\n"
    prompt += f"\nTexte à traduire :\n{text}"
    return prompt

def build_explanation_prompt(text, translation, source_lang, target_lang, terms=None):
    return (
        "Explique brièvement les principaux choix de traduction, en 2 ou 3 phrases. "
        "Ne retraduis pas le texte.\n"
        f"Langue source : {LANGUAGE_NAMES[source_lang]}\n"
        f"Langue cible : {LANGUAGE_NAMES[target_lang]}\n"
        f"Texte source : {text}\n"
        f"Traduction : {translation}\n"
        f"Termes imposés : {terms or 'aucun'}"
    )
