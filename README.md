# Intelligent Review Filter API

## Description

Cette API permet d'analyser automatiquement des avis clients provenant d'une plateforme e-commerce.

Elle réalise deux analyses principales :

- **Classification du sentiment** :
  - positif
  - négatif
  - neutre

- **Détection des avis urgents** :
  - fraude
  - arnaque
  - plainte
  - litige

Le service utilise un modèle de Machine Learning provenant de Hugging Face et expose une API REST développée avec FastAPI.

---

## Objectif du projet

L'objectif est d'aider une équipe support à identifier rapidement :

- les clients satisfaits ;
- les clients mécontents ;
- les situations nécessitant une intervention urgente.

---

## Technologies utilisées

- Python
- FastAPI
- Uvicorn
- Hugging Face Transformers
- PyTorch
- Pydantic
- python-dotenv

Modèle de sentiment utilisé :

```
ac0hik/Sentiment_Analysis_French
```

Ce modèle est basé sur **CamemBERT** et permet de classifier des textes français selon trois catégories :

- positive
- negative
- neutral

---

## Structure du projet

```
sentiment-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py          # API FastAPI
│   ├── model.py         # Chargement et utilisation du modèle IA
│   └── schemas.py       # Modèles de validation des données
│
├── models_evaluation.md # Comparaison des modèles Hugging Face
├── requirements.txt     # Dépendances Python
├── README.md            # Documentation du projet
├── .env.example         # Exemple des variables d'environnement
└── tests/               # Tests du projet
```

---

# Installation

## 1. Cloner le projet

```bash
git clone <url-du-repo>
cd sentiment-api
```

---

## 2. Créer un environnement virtuel

Linux :

```bash
python3 -m venv .venv
```

Activer l'environnement virtuel :

```bash
source .venv/bin/activate
```

---

## 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

# Variables d'environnement

Le projet utilise un token Hugging Face pour l'authentification auprès du Hub.

Créer un fichier `.env` à la racine du projet :

```env
HF_TOKEN=votre_token_huggingface
```

Le fichier `.env` contient des informations sensibles et ne doit jamais être envoyé sur GitHub.

Un fichier `.env.example` est fourni comme modèle :

```env
HF_TOKEN=
```

---

# Lancement de l'application

Démarrer le serveur FastAPI :

```bash
uvicorn app.main:app --reload
```

L'API sera accessible à l'adresse :

```
http://127.0.0.1:8000
```

---

# Documentation API

FastAPI fournit une interface Swagger automatique :

```
http://127.0.0.1:8000/docs
```

Elle permet de tester les endpoints directement depuis le navigateur.

---

# Endpoint disponible

## POST `/analyze-review`

Analyse un avis client et retourne son sentiment ainsi qu'un indicateur d'urgence.

---

## Exemple de requête

```json
{
  "text": "Le produit est excellent, je recommande"
}
```

---

## Exemple de réponse

```json
{
  "sentiment": "positive",
  "is_urgent": false
}
```

---

# Exemple d'avis urgent

## Requête

```json
{
  "text": "Je suis victime d'une arnaque, je vais porter plainte"
}
```

## Réponse

```json
{
  "sentiment": "negative",
  "is_urgent": true
}
```

---

# Fonctionnement interne

Le modèle Hugging Face est chargé une seule fois au démarrage de l'application.

Architecture :

```
Client
  |
  | POST /analyze-review
  |
  ▼
FastAPI
  |
  ▼
Validation Pydantic
  |
  ▼
Modèle CamemBERT
  |
  ▼
Analyse du sentiment
  |
  ▼
Détection d'urgence
  |
  ▼
Réponse JSON
```

---

# Évaluation des modèles

Deux modèles Hugging Face ont été étudiés :

- `tabularisai/multilingual-sentiment-analysis`
- `ac0hik/Sentiment_Analysis_French`

La comparaison détaillée est disponible dans :

```
models_evaluation.md
```

Le modèle final choisi est :

```
ac0hik/Sentiment_Analysis_French
```

car il est spécialisé dans l'analyse de sentiment en français et possède une licence compatible avec l'utilisation commerciale.

---

# Améliorations possibles

Quelques évolutions possibles :

- ajouter davantage de règles de détection d'urgence ;
- ajouter des tests automatisés ;
- utiliser un modèle plus léger pour réduire la latence ;
- ajouter un système de logs ;
- déployer l'API avec Docker.