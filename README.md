# Traducteur IA avec glossaire

Projet de traduction français / arabe / anglais avec Ollama, Qwen, glossaire et Gradio.

Développé par : Lahbaeil Mohamed Aymen  /Aouay Mohamed Maymoun  

## 1. Prérequis

- Python 3.10 ou supérieur
- Ollama installé
- Un modèle Qwen compatible téléchargé dans Ollama

Exemple :
```bash
ollama pull qwen2.5:7b
ollama list
```

Le nom du modèle est configurable dans `config/settings.py`.

## 2. Installation

Depuis le dossier `traducteur_ia` :

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

Vérifier qu'Ollama fonctionne :
```bash
ollama serve
```
Dans un autre terminal, lancer :
```bash
python app.py 
```

## 3.  Architecture du projet

Le projet est organisé selon l'architecture suivante :

text
traducteur_ia/
│
├── config/
│   └── settings.py
│
├── data/
│   ├── glossary.csv
│   └── fichiers_corpus.csv
│
├── experiments/
│   ├── run_experiments.py
│   ├── translations.csv
│   └── results.csv
│
├── reports/
│
├── src/
│   ├── translator.py
│   ├── glossary.py
│   └── evaluator.py
│
├── tests/
│   ├── test_evaluator.py
│   ├── test_glossary.py
│   └── test_translator.py
│
├── app.py
├── requirements.txt
└── README.md

Description des composants
config/ : contient les paramètres et la configuration du modèle Qwen.
data/ : contient le glossaire multilingue et les corpus de traduction.
experiments/ : contient les scripts d'expérimentation et les résultats des traductions.
reports/ : contient les rapports et les analyses des expériences.
src/ : contient les modules principaux du système :
translator.py : gestion de la traduction avec Ollama et Qwen.
glossary.py : gestion et application du glossaire.
evaluator.py : évaluation de la qualité des traductions.
tests/ : contient les tests unitaires des différents modules.
app.py : lance l'interface utilisateur avec Gradio.
requirements.txt : contient les dépendances Python.
README.md : documentation du projet.
Développeur
Nom du projet : Traducteur IA avec glossaire.
Technologies : Python, Ollama, Qwen et Gradio.
Langues prises en charge : Français, Arabe et Anglais.

## 4. Interface

Ouvrir l'adresse locale indiquée par Gradio dans le terminal.

Vous pouvez arrêter l'application app.py en utilisant le raccourci clavier Ctrl + C dans le terminal.

## 5. Données

- `data/glossary.csv` : colonnes obligatoires `fr,ar,en`.
- Chaque corpus CSV : colonnes obligatoires `source,reference`.
- Les fichiers de corpus fournis sont de petits exemples uniquement. Ils ne remplacent pas les 200 paires exigées par direction.
- `technical_sentences.csv` est un modèle de départ à compléter et vérifier avec le binôme.

## 6. Expériences

Après avoir préparé les six corpus (200 paires chacun) :
```bash
python experiments/run_experiments.py
```

Les traductions sont enregistrées dans `experiments/translations.csv` et les scores dans `experiments/results.csv`.

## 7. Tests

```bash
python -m pytest -v
```

## Remarques 

- Fixer la version du modèle et les paramètres avant les expériences.
- Garder les mêmes phrases pour les deux modes.
- Contrôler manuellement les références et les termes du glossaire.
- La détection actuelle recherche les formes exactes du glossaire après une normalisation arabe légère ; elle ne reconnaît pas toutes les variantes grammaticales.
- La mesure du respect du glossaire est une première version et doit être validée, surtout pour l'arabe.
- Ne pas mélanger les 50 phrases techniques créées par le binôme avec le corpus de développement.



