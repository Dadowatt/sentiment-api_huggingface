# Évaluation des modèles d'analyse d'avis e-commerce

## Contexte

L'objectif est de sélectionner des modèles capables d'analyser automatiquement
des avis clients pour une plateforme e-commerce.

Le système doit :
- analyser le sentiment d'un avis (Positif, Neutre, Négatif) ;
- détecter automatiquement les situations urgentes (litiges, plaintes, demandes critiques).

Critères de sélection :
- adaptation au français ;
- support éventuel de l'anglais ;
- taille du modèle ;
- licence compatible avec un usage commercial ;
- qualité de classification ;
- facilité d'intégration dans une API FastAPI.

---

# 1. Évaluation des modèles de sentiment

## Modèle candidat 1 : ac0hik/Sentiment_Analysis_French

## Informations générales

- Nom Hugging Face : ac0hik/Sentiment_Analysis_French
- Lien : https://huggingface.co/ac0hik/Sentiment_Analysis_French
- Tâche : Classification de sentiment
- Architecture : CamemBERT

## Caractéristiques techniques

- Taille : environ 443 MB
- Nombre de paramètres : environ 0.1B
- Langue : Français
- Nombre de classes : 3

Classes retournées :
- Positive
- Negative
- Neutral

## Licence

- Licence : MIT

## Analyse

Points positifs :
- Modèle spécialisé pour le français.
- Les classes correspondent directement au besoin du projet.
- Taille adaptée pour un micro-service FastAPI.
- Licence compatible avec un usage commercial.

Points négatifs :
- Limité aux textes français.
- Moins adapté si la plateforme reçoit des avis en anglais.

## Décision

Modèle non retenu car le projet nécessite une solution plus flexible
pouvant gérer plusieurs langues.


---

# Modèle candidat 2 : cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual

## Informations générales

- Nom Hugging Face :
  cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual

- Lien :
  https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual

- Tâche :
  Classification de sentiment multilingue

- Architecture :
  XLM-RoBERTa

## Caractéristiques techniques

- Taille : 1.13GB
- Nombre de paramètres :0.3B
- Langues :
  Multilingue dont français et anglais

Classes retournées :
- Positive
- Neutral
- Negative

## Licence

- Licence : Apache-2.0

## Analyse

Points positifs :
- Supporte plusieurs langues dont le français et l'anglais.
- Adapté aux textes courts comme les commentaires clients.
- Licence compatible avec un usage commercial.
- Bon compromis entre taille et performance.

Points négatifs :
- Plus lourd qu'un modèle spécialisé uniquement français.

## Décision

Modèle retenu pour l'analyse de sentiment dans l'API FastAPI.

---

# 2. Modèle utilisé pour la détection d'urgence

## Modèle : MoritzLaurer/mDeBERTa-v3-base-mnli-xnli

## Informations générales

- Nom Hugging Face :
  MoritzLaurer/mDeBERTa-v3-base-mnli-xnli

- Lien :
  https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli

- Tâche :
  Zero-Shot Classification

- Architecture :
  mDeBERTa-v3

## Caractéristiques techniques

- Taille : environ 700-900 MB
- Langues supportées :
  Multilingue dont français et anglais

## Fonctionnement

Contrairement à un modèle de classification classique,
ce modèle permet de définir les catégories au moment de l'utilisation.

Dans ce projet, il est utilisé pour déterminer si un avis correspond
à une situation urgente.

Catégorie utilisée :

- urgent

Exemple :

Texte :
"Je veux un remboursement immédiat sinon je porte plainte."

Résultat :

- urgent : 99 %

Le score obtenu permet de déterminer la valeur du champ :

```json
{
  "is_urgent": true
}