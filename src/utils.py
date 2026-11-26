def validate_direction(source_lang, target_lang):
    supported = {"fr", "ar", "en"}
    if source_lang not in supported or target_lang not in supported:
        raise ValueError("Langues prises en charge : fr, ar, en.")
    if source_lang == target_lang:
        raise ValueError("La langue source et la langue cible doivent être différentes.")
