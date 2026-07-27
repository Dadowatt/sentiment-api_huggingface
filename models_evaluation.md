# Évaluation des modèles d'analyse de sentiment

## Contexte

L'objectif est de sélectionner un modèle de classification de sentiment
pour une API d'analyse automatique d'avis e-commerce.

Critères de sélection :
- adaptation au français ;
- taille du modèle ;
- licence compatible avec un usage commercial ;
- capacité de classification sentiment ;
- facilité d'intégration dans une API FastAPI.

---

# Modèle candidat 1 : tabularisai/multilingual-sentiment-analysis

## Informations générales

- Nom Hugging Face : tabularisai/multilingual-sentiment-analysis
- Lien : https://huggingface.co/tabularisai/multilingual-sentiment-analysis
- Tâche : Text Classification - Sentiment Analysis
- Modèle de base : distilbert/distilbert-base-multilingual-cased

## Caractéristiques techniques

- Taille :541 MB 
- Nombre de paramètres: 0.1B paramètres
- Type Tensor : F32
- Langues supportées : Multilingue dont français
- Nombre de classes : 5 
- Classes: Very Negative, Negative, Neutral, Positive, Very Positive

## Licence

- Licence : CC-BY-NC-4.0

## Analyse

Points positifs :
- Supporte plusieurs langues dont le français.
- Adapté à l'analyse de commentaires clients.
- Taille raisonnable pour une API.

Points négatifs :
- La licence CC-BY-NC-4.0 interdit l'utilisation commerciale.
- Les sorties utilisent 5 classes alors que le projet demande 3 classes.

## Décision

Modèle non retenu à cause de sa licence incompatible avec un usage commercial.

---

# Modèle candidat 2 : ac0hik/Sentiment_Analysis_French

## Informations générales

- Nom Hugging Face : ac0hik/Sentiment_Analysis_French
- Lien : https://huggingface.co/ac0hik/Sentiment_Analysis_French
- Tâche : Classification de sentiment en français.
- Modèle de base : camembert-base

## Caractéristiques techniques


- Taille : 443 MB 
- Nombre de paramètres : 0.1B paramètres 
- Type Tensor : F32 
- Langue : Français 
- Nombre de classes : 3 
- Classes : Positive, Negative, Neutral 
- Accuracy : 0.7654 

## Licence

- Licence : MIT

## Analyse

Points positifs :
- Spécialisé pour la langue française.
- Les classes correspondent directement au besoin du projet.
- Licence MIT compatible avec un usage commercial.
- Taille adaptée à un micro-service.

Points négatifs :
- Limité au français.

## Décision

Modèle retenu pour l'API FastAPI.