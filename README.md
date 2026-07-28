# Intelligent Review Filter API

## Description

Cette API FastAPI permet d'analyser automatiquement des avis clients provenant d'une plateforme e-commerce.

Elle réalise deux analyses :

- **Analyse du sentiment**
  - positive
  - neutral
  - negative

- **Détection d'urgence**
  - identification automatique des avis nécessitant une intervention rapide.

Le service utilise des modèles Hugging Face et expose une API REST.

---

# Objectif du projet

L'objectif est d'aider une équipe support à identifier rapidement :

- les clients satisfaits ;
- les clients mécontents ;
- les situations urgentes.

L'analyse automatique permet de réduire le temps de traitement manuel des avis.

---

# Technologies utilisées

- Python
- FastAPI
- Uvicorn
- Hugging Face Transformers
- PyTorch
- Pydantic
- python-dotenv

---

# Modèles utilisés

## Modèle d'analyse de sentiment

Modèle :

```
cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual
```

Architecture :
```
XLM-RoBERTa
```

Ce modèle permet une classification de sentiment multilingue.

Classes retournées :

- positive
- neutral
- negative

Il supporte plusieurs langues dont le français et l'anglais.

---

## Modèle de détection d'urgence

Modèle :

```
MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
```

Architecture :

```
mDeBERTa-v3
```

Ce modèle utilise une approche **Zero-Shot Classification**.

Il permet de détecter si un avis correspond à une situation urgente sans utiliser une liste fixe de mots-clés.

Catégorie utilisée :

```
urgent
```

---

# Structure du projet

```
sentiment-api/
│
├── app/
│   ├── main.py          # API FastAPI
│   ├── model.py         # Chargement et utilisation des modèles
│   └── schemas.py       # Validation des données
│
├── models_evaluation.md # Comparaison des modèles
├── requirements.txt
├── README.md
├── .env.example
└── tests/
```

---

# Installation

## Cloner le projet

```bash
git clone <url-du-repo>
cd sentiment-api
```

## Créer un environnement virtuel

```bash
python3 -m venv .venv
```

Activation :

```bash
source .venv/bin/activate
```

## Installer les dépendances

```bash
pip install -r requirements.txt
```

---

# Variables d'environnement

Créer un fichier `.env` à la racine :

```env
HF_TOKEN=votre_token_huggingface
```

Le fichier `.env` ne doit jamais être envoyé sur GitHub.

Un fichier `.env.example` est fourni :

```env
HF_TOKEN=
```

---

# Lancer l'application

Démarrer le serveur :

```bash
uvicorn app.main:app --reload
```

L'API est disponible sur :

```
http://127.0.0.1:8000
```

Documentation Swagger :

```
http://127.0.0.1:8000/docs
```

---

# Endpoint API

## POST /analyze-review

Analyse un avis client.

### Exemple de requête

```json
{
  "text": "Le produit est excellent, je recommande."
}
```

### Exemple de réponse

```json
{
  "sentiment": "positive",
  "score": 0.98,
  "is_urgent": false
}
```

---

# Exemple d'avis urgent

Requête :

```json
{
  "text": "Je veux un remboursement immédiat sinon je porte plainte."
}
```

Réponse :

```json
{
  "sentiment": "negative",
  "score": 0.99,
  "is_urgent": true
}
```

# Sécurité et robustesse

Le projet applique plusieurs bonnes pratiques :

- utilisation d'un fichier `.env` pour les secrets ;
- validation des entrées avec Pydantic ;
- limitation de la taille des textes ;
- chargement unique des modèles ;
- gestion des erreurs API.

---

# Évaluation des modèles

La comparaison des modèles Hugging Face est disponible dans :

```
models_evaluation.md
```

Modèle final sentiment :

```
cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual
```

Choisi pour :

- son support multilingue ;
- sa compatibilité avec les avis en français et anglais ;
- son adaptation aux textes courts.

Modèle final urgence :

```
MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
```

Choisi pour :

- son approche Zero-Shot ;
- sa flexibilité ;
- sa capacité à détecter les situations urgentes sans règles manuelles.

---
