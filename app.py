
import gradio as gr
from config.settings import MODEL_NAME
from src.glossary import Glossary
from src.translator import OllamaTranslator

# Initialisation
glossary = Glossary("data/glossary.csv")
translator = OllamaTranslator(model=MODEL_NAME)

LANGUAGES = {
    "Français": "fr",
    "العربية": "ar",
    "English": "en"
}

# CSS pour masquer les éléments Gradio
custom_css = """
footer {
    display: none !important;
}

.gradio-container footer {
    display: none !important;
}

.built-with {
    display: none !important;
}

.api-info {
    display: none !important;
}
"""

def translate_text(text, source_name, target_name, use_glossary, explain):

    if not text or not text.strip():
        raise gr.Error("Veuillez saisir un texte à traduire.")

    source = LANGUAGES[source_name]
    target = LANGUAGES[target_name]

    if source == target:
        raise gr.Error("Choisissez deux langues différentes.")

    terms = glossary.find_terms(text, source, target) if use_glossary else []

    result = translator.translate(
        text=text,
        source_lang=source,
        target_lang=target,
        terms=terms,
        explain=False,
    )

    explanation = ""

    if explain:
        explanation = translator.explain_choices(
            text=text,
            translation=result,
            source_lang=source,
            target_lang=target,
            terms=terms
        )

    detected = "\n".join(
        f"- {item['source']} → {item['target']}"
        for item in terms
    ) or "Aucun terme du glossaire détecté."

    return result, detected, explanation


# Interface Gradio
with gr.Blocks(
    title="Traducteur IA avec glossaire",
    css=custom_css
) as demo:

    gr.Markdown("# Traducteur IA — Français / Arabe / Anglais")

    gr.Markdown(
        "Traduction locale avec Ollama et respect d'un glossaire technique."
    )

    with gr.Row():
        source = gr.Dropdown(
            list(LANGUAGES.keys()),
            value="Français",
            label="Langue source"
        )

        target = gr.Dropdown(
            list(LANGUAGES.keys()),
            value="العربية",
            label="Langue cible"
        )

    text = gr.Textbox(
        lines=6,
        label="Texte à traduire",
        placeholder="Saisissez votre texte..."
    )

    with gr.Row():
        use_glossary = gr.Checkbox(
            value=True,
            label="Utiliser le glossaire"
        )

        explain = gr.Checkbox(
            value=False,
            label="Demander une explication des choix"
        )

    button = gr.Button("Traduire", variant="primary")

    output = gr.Textbox(
        lines=6,
        label="Traduction"
    )

    detected = gr.Textbox(
        lines=5,
        label="Termes du glossaire détectés"
    )

    explanation = gr.Textbox(
        lines=4,
        label="Explication du modèle"
    )

    button.click(
        translate_text,
        inputs=[
            text,
            source,
            target,
            use_glossary,
            explain
        ],
        outputs=[
            output,
            detected,
            explanation
        ],
    )


# Lancement unique de l'application
if __name__ == "__main__":
    demo.launch(inbrowser=True)
