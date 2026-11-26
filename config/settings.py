from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
CORPUS_DIR = DATA_DIR / "corpus"
GLOSSARY_PATH = DATA_DIR / "glossary.csv"

# Le nom doit correspondre à un modèle déjà téléchargé dans Ollama.
MODEL_NAME = "qwen2.5:7b"
OLLAMA_HOST = "http://localhost:11434"
REQUEST_TIMEOUT = 180
