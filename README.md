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


## 8. Documentation de la partie Intelligence Artificielle

Cette section détaille ce qui relève réellement de l'IA dans le projet : modèle, bibliothèques, données, prétraitement, méthode, protocole de test, métriques, résultats et limites.

### 8.1 Ce qui relève réellement de l'IA

Dans ce projet, **une seule brique est de l'intelligence artificielle** : le modèle de langage Qwen2.5-7B. Tout le reste est du code classique qui prépare ses entrées ou mesure ses sorties.

| Composant | Fichier | Nature | Rôle |
|---|---|---|---|
| **Qwen2.5-7B** (LLM pré-entraîné) | `src/translator.py` | **IA (réseau de neurones)** | Produit la traduction et, en option, l'explication des choix |
| Construction des prompts | `src/prompts.py` | Technique d'IA (prompt engineering) | Donne au modèle ses instructions et le glossaire |
| Détection des termes du glossaire | `src/glossary.py` | Règles (recherche de sous-chaînes) | Repère les termes à imposer **avant** d'appeler le modèle |
| BLEU, chrF | `src/evaluator.py` | Métriques statistiques (sacreBLEU) | Compare la sortie du modèle à une référence humaine |
| Respect du glossaire | `src/evaluator.py` | Règles (recherche de sous-chaînes) | Vérifie la présence des équivalents imposés |
| Interface | `app.py` | Application web (Gradio) | Saisie et affichage |

**Il n'y a ni entraînement ni fine-tuning dans ce projet** : le modèle est utilisé tel quel, en inférence (voir section 8.6). L'apport propre du projet est l'intégration du glossaire et le protocole d'évaluation.

#### Chaîne de traitement

```
Texte saisi ──► Détection des termes du glossaire (règles)
                         │
                         ▼
              Construction du prompt (consigne + glossaire obligatoire + texte)
                         │
                         ▼
              Qwen2.5-7B via Ollama (temperature = 0)  ◄── seule étape "IA"
                         │
                         ▼
                    Traduction  ──►  (option) 2ᵉ appel au modèle : explication des choix
```

### 8.2 Modèle utilisé

| Élément | Valeur |
|---|---|
| Modèle | **Qwen2.5-7B** (Alibaba Cloud), étiquette Ollama `qwen2.5:7b` (configurable dans `config/settings.py`) |
| Type | LLM génératif, Transformer de type décodeur seul, environ 7,6 milliards de paramètres |
| Langues | Modèle multilingue couvrant notamment le français, l'arabe et l'anglais |
| Exécution | Locale, via le serveur **Ollama** (aucune donnée envoyée à un service externe) |
| Quantification | Version distribuée par Ollama (quantifiée, généralement Q4_K_M) — voir `ollama show qwen2.5:7b` |
| Approche | **Zero-shot prompting** : aucun exemple de traduction n'est fourni au modèle |
| Paramètres d'inférence | `temperature = 0` (décodage le plus déterministe possible) ; autres options d'Ollama laissées par défaut |
| Version testée | ⚠️ *À compléter : sortie de `ollama --version` et empreinte (digest) de `ollama list`* |

#### Prompt de traduction (`src/prompts.py`)

```
Tu es un traducteur professionnel spécialisé dans les textes techniques.
Traduis le texte du {langue_source} vers le {langue_cible}.
Conserve le sens, le registre et les informations du texte.
Retourne uniquement la traduction, sans commentaire.

Glossaire obligatoire :                  ← ajouté seulement si des termes sont détectés
- {terme_source} = {terme_cible}
Utilise exactement les équivalents indiqués lorsque ces termes apparaissent.

Texte à traduire :
{texte}
```

#### Rôle du glossaire

Le glossaire n'est **pas** appris par le modèle : il est transmis dans le prompt (*in-context*). Le modèle est donc *invité* à respecter les équivalents, sans garantie. C'est précisément ce que la métrique « respect du glossaire » est censée mesurer.

#### Explication des choix (optionnelle)

Si la case est cochée dans l'interface, un second appel au modèle (`build_explanation_prompt`) lui demande d'expliquer en 2 ou 3 phrases ses choix de traduction. Cette explication est **générée par le modèle** : elle n'est pas vérifiée et peut être inexacte.

### 8.3 Bibliothèques

| Bibliothèque | Usage dans le projet |
|---|---|
| `ollama` (client Python ≥ 0.4) | Appels au modèle local (`ollama.generate`) |
| `gradio` ≥ 5.0 | Interface web |
| `pandas` ≥ 2.0 | Lecture/écriture des corpus et des résultats |
| `sacrebleu` ≥ 2.4 | Calcul de BLEU et chrF |
| `pytest` ≥ 8.0 | Tests unitaires |
| Bibliothèque standard | `csv`, `re`, `unicodedata`, `pathlib` (glossaire et normalisation) |
| `datasets` ≥ 3.0 | Déclarée dans `requirements.txt` mais **non utilisée** par le code actuel |

Environnement de développement : Python 3.13 (Windows).

### 8.4 Données

#### 8.4.1 Corpus d'évaluation

| Élément | Description |
|---|---|
| Emplacement | `data/corpus/` — un fichier par direction, colonnes `source,reference` |
| Contenu | Phrases courtes de la vie courante avec une traduction humaine de référence |
| Volume | **200 paires par direction**, soit **1 200 phrases sources** et **2 400 traductions** produites (2 modes × 6 directions × 200) |
| Source | ⚠️ *À compléter : nom du jeu de données, URL, licence, date de téléchargement* |

| Direction | Paires | Longueur moyenne de la source (caractères) | Longueur max |
|---|---|---|---|
| fr → ar | 200 | 33,0 | 211 |
| ar → fr | 200 | 22,8 | 145 |
| fr → en | 200 | 40,2 | 133 |
| en → fr | 200 | 34,4 | 122 |
| ar → en | 200 | 18,5 | 50 |
| en → ar | 200 | 26,2 | 68 |

**Les six fichiers ne contiennent que trois jeux distincts de 200 paires**, chacun utilisé dans les deux sens : `ar_fr` est exactement `fr_ar` inversé (200/200 paires communes), de même pour `en_fr`/`fr_en` et `en_ar`/`ar_en`. Les trois jeux (FR–EN, FR–AR, AR–EN) n'ont aucune phrase française en commun. Il y a donc **600 paires distinctes** au total.

#### 8.4.2 Glossaire

| Élément | Description |
|---|---|
| Fichier | `data/glossary.csv`, colonnes `fr,ar,en` |
| Taille | **50 termes** techniques d'IA et d'informatique (ex. *Intelligence artificielle / الذكاء الاصطناعي / Artificial intelligence*) |
| Origine | ⚠️ *À compléter : constitué par l'équipe ? à partir de quelle ressource ?* |

#### 8.4.3 Phrases techniques

`data/technical_sentences.csv` : **50 phrases françaises** du domaine de l'IA, avec référence arabe et anglaise (colonnes `source_fr,reference_ar,reference_en`), rédigées pour tester le glossaire. Aucune de ces phrases ne figure dans les corpus d'évaluation. **Ce jeu n'est pas encore exploité par `run_experiments.py`** (voir section 8.10).

#### 8.4.4 Répartition des données

Le modèle n'étant pas entraîné, **il n'y a pas de découpage entraînement / validation / test**. Les 200 paires de chaque direction constituent un **jeu de test unique**. ⚠️ *À confirmer : le prompt a-t-il été ajusté en observant ces 200 paires ? Si oui, le préciser, car cela fragilise l'indépendance du test.*

### 8.5 Prétraitement

**Corpus** (`src/dataset.py`, `load_parallel_csv`) :
1. Vérification des colonnes `source` et `reference`
2. Suppression des lignes vides ou incomplètes
3. Suppression des espaces en début/fin de phrase
4. Suppression des doublons exacts
5. Conservation des 200 premières paires (`.head(200)`)

**Texte envoyé au modèle** : aucun prétraitement. La phrase est transmise telle quelle, le modèle effectue sa propre tokenisation.

**Détection du glossaire** (`src/glossary.py`, `normalize`) : normalisation Unicode NFC et mise en minuscules (`casefold`) ; pour l'arabe, suppression des diacritiques et du tatwîl, unification des formes de l'alif (`أ إ آ → ا`) et du `ى → ي`. Les termes les plus longs sont testés en premier pour éviter les correspondances partielles. La recherche porte sur des **sous-chaînes exactes**, sans analyse grammaticale.

**Non traité** : certaines références arabes contiennent des marques de direction invisibles (U+200E / U+200F, 7 cas sur 200 dans `en_ar`) qui n'ont pas été nettoyées.

### 8.6 Méthode d'entraînement

**Aucun entraînement, aucun fine-tuning.** Qwen2.5-7B a été pré-entraîné par son éditeur ; il est ici utilisé en **inférence seule**. Les seuls « réglages » sont :
- la rédaction du prompt (section 8.2) ;
- `temperature = 0` ;
- l'ajout du glossaire dans le prompt.

Il n'y a donc ni fonction de perte, ni époques, ni taux d'apprentissage, ni courbe d'apprentissage à présenter.

### 8.7 Protocole de test

Script : `experiments/run_experiments.py`.

Pour chacune des 6 directions, et pour chacune des 200 paires :
1. Détection des termes du glossaire dans la phrase source.
2. **Mode `sans_glossaire`** (référence de comparaison) : traduction avec un prompt **sans** glossaire.
3. **Mode `avec_glossaire`** : traduction avec les termes détectés ajoutés au prompt.
4. Enregistrement des deux traductions dans `experiments/translations.csv`.

Puis, par direction et par mode : calcul de BLEU et chrF sur les 200 phrases (niveau corpus), et du respect du glossaire pour le mode `avec_glossaire`, enregistrés dans `experiments/results.csv`.

Remarque : le script ajoute les lignes à `experiments/results.csv` à chaque exécution. Supprimer ce fichier avant de relancer les expériences pour éviter les doublons.

Conditions identiques entre les deux modes : mêmes phrases, même modèle, mêmes paramètres. Une seule exécution par configuration (pas de répétition).

| Exécution finale | |
|---|---|
| Date | 6 décembre 2026 (d'après les horodatages des fichiers de résultats) |
| Machine | ⚠️ *À compléter : processeur / carte graphique / RAM* |

### 8.8 Métriques d'évaluation

Calculées avec `sacrebleu` (paramètres par défaut), niveau corpus :

| Métrique | Principe | Lecture |
|---|---|---|
| **BLEU** (0–100) | Recouvrement de mots et de groupes de 1 à 4 mots entre la traduction et la référence | Plus c'est haut, mieux c'est. Sévère : une paraphrase correcte mais différente de la référence est pénalisée |
| **chrF** (0–100) | Recouvrement de séquences de caractères | Plus tolérant que BLEU aux variations de forme ; mieux adapté aux langues riches en morphologie comme l'arabe |
| **Respect du glossaire** (%) | Pour chaque phrase contenant au moins un terme détecté, part des équivalents imposés retrouvés (après normalisation) dans la traduction ; moyenne sur ces phrases | Mesure maison, **non standard** (voir limites) |

### 8.9 Résultats obtenus

Exécution finale, 200 paires par direction. Les deux valeurs sont données sous la forme *sans glossaire → avec glossaire*.

| Direction | BLEU | chrF | Respect du glossaire |
|---|---|---|---|
| fr → ar | 14.4 → 13.8 | 42.7 → 42.6 | 0 % (1 phrase concernée) |
| en → ar | 18.3 → 18.7 | 46.4 → 46.5 | non mesurable (aucun terme détecté) |
| ar → fr | 36.4 → 36.9 | 58.1 → 58.5 | non mesurable (aucun terme détecté) |
| en → fr | 43.6 → 43.4 | 63.4 → 63.3 | non mesurable (aucun terme détecté) |
| fr → en | 49.8 → 49.8 | 67.4 → 67.6 | non mesurable (aucun terme détecté) |
| ar → en | 51.1 → 51.3 | 65.6 → 65.9 | 0 % (1 phrase concernée) |

#### Interprétation

- **Qualité selon la direction.** Les traductions *vers l'arabe* obtiennent les scores les plus bas (BLEU 14.4 et 18.3 contre 36 à 51 pour les autres directions), avec le même classement en chrF. Hypothèse (non testée) : la richesse morphologique de l'arabe et la variabilité de son orthographe rendent difficile la correspondance exacte avec une unique référence humaine.
- **Effet du glossaire : non démontré.** Les écarts entre les deux modes restent inférieurs à 0,7 point de BLEU et 0,5 point de chrF dans les deux sens. Ils ne sont pas interprétables comme un effet du glossaire, pour la raison suivante : sur ce corpus de phrases courantes, **le glossaire technique ne se déclenche presque jamais** (2 phrases sur 1 200, voir ci-dessous). Dans plus de 99 % des cas, les deux modes reçoivent donc **exactement le même prompt**, et leurs différences proviennent de la variabilité du modèle.
- **Respect du glossaire.** Les deux valeurs à 0 % reposent chacune sur **une seule phrase**, et ces deux détections sont des **faux positifs** de la recherche par sous-chaîne : « Rappel » trouvé dans « *rappelle* » (fr → ar) et « وزن » trouvé dans « *فوزنا* » (ar → en). Ces chiffres ne mesurent donc pas la capacité du modèle à respecter un glossaire.

### 8.10 Limites

**Sur l'évaluation du glossaire (limite principale)**
- Le corpus est généraliste alors que le glossaire est technique : il n'y a quasiment aucun terme à imposer. L'objectif du projet (respect d'un glossaire) **n'est pas évalué de façon concluante** par les expériences actuelles.
- Les 50 phrases techniques prévues à cet effet (`technical_sentences.csv`) ne sont pas encore passées dans le protocole.
- La détection par sous-chaîne produit des faux positifs (mot contenu dans un autre) et ignore les variantes grammaticales (pluriels, conjugaisons, préfixes et suffixes arabes).
- La métrique de respect du glossaire est une première version, non validée, en particulier pour l'arabe.

**Sur la variabilité**
- Malgré `temperature = 0`, deux exécutions avec **le même prompt** ne donnent pas toujours la même traduction : entre les deux modes, 7 à 19 phrases sur 200 diffèrent selon la direction, alors que les prompts sont identiques pour presque toutes (calcul à partir de `translations.csv`). Les écarts inférieurs à environ 1 point de BLEU ne sont donc pas significatifs.
- Une seule exécution par configuration, aucun intervalle de confiance, aucun test statistique.

**Sur les données**
- Seulement 200 phrases courtes par direction : BLEU est instable sur de petits corpus et sur des phrases brèves.
- Les trois jeux de paires sont différents (FR–EN, FR–AR, AR–EN, longueurs moyennes très différentes) : **comparer les directions entre elles est à prendre avec précaution**. Les deux sens d'une même paire de langues utilisent en revanche les mêmes phrases.
- Une seule référence humaine par phrase : des traductions correctes mais différentes sont pénalisées.
- Phrases de la vie courante : les scores ne préjugent pas de la qualité sur des textes techniques longs.

**Sur le modèle**
- Un modèle de 7 milliards de paramètres quantifié est moins performant que les très grands modèles, surtout pour l'arabe.
- Le modèle peut ignorer une consigne du glossaire, ajouter du texte non demandé ou halluciner.
- L'explication des choix est générée par le modèle, sans vérification.
- Pas d'évaluation humaine, pas de métrique neuronale (COMET, BERTScore), et le tableau d'analyse d'erreurs (`experiments/analysis.csv`) est encore vide.