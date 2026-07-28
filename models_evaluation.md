# Évaluation des modèles de sentiment

## Objectif

L'objectif est de sélectionner un modèle de classification de sentiment pour une API FastAPI d'analyse automatique d'avis clients e-commerce.

Les critères de sélection sont :

- Support des classes Positive / Neutral / Negative.
- Compatibilité avec un usage commercial.
- Adaptation au français.
- Capacité à gérer plusieurs langues.
- Taille adaptée à un déploiement local.

Deux modèles ont été comparés :

- `ac0hik/Sentiment_Analysis_French`
- `clapAI/roberta-base-multilingual-sentiment`

---

# Modèle candidat 1 : ac0hik/Sentiment_Analysis_French

## Informations générales

- **Nom Hugging Face :** `ac0hik/Sentiment_Analysis_French`
- **Lien :** https://huggingface.co/ac0hik/Sentiment_Analysis_French
- **Tâche :** Classification de sentiment
- **Architecture :** CamemBERT

## Caractéristiques techniques

- **Langue :** Français uniquement
- **Taille :** 443 MB
- **Nombre de paramètres :** 0.1B
- **Nombre de classes :** 3

Classes retournées :

- Positive
- Neutral
- Negative

## Licence

- **Licence :** MIT

Cette licence permet une utilisation commerciale, une modification et une redistribution du modèle.

## Analyse

### Points forts

- Modèle spécialisé dans la compréhension du français.
- Très adapté aux avis clients francophones.
- Classes directement compatibles avec le besoin du projet.
- Taille raisonnable pour une intégration dans une API FastAPI.
- Licence claire et compatible avec un usage commercial.

### Limites

- Limité aux textes en français.
- Nécessite un autre modèle pour gérer des avis dans d'autres langues.

## Décision

Ce modèle n'a pas été retenu car le projet nécessite une solution plus flexible pouvant gérer plusieurs langues.

---

# Modèle candidat 2 : clapAI/roberta-base-multilingual-sentiment

## Informations générales

- **Nom Hugging Face :** `clapAI/roberta-base-multilingual-sentiment`
- **Lien :** https://huggingface.co/clapAI/roberta-base-multilingual-sentiment
- **Tâche :** Classification de sentiment multilingue
- **Architecture :** XLM-RoBERTa

## Caractéristiques techniques

- **Langues :** Multilingue
- **Adaptation française :** Oui
- **Taille :** 556MB
- **Nombre de parametre :** 0.3B
- **Nombre de classes :** 3

Classes retournées :

- Positive
- Neutral
- Negative

## Licence

- **Licence :** Apache-2.0

Cette licence autorise l'utilisation commerciale du modèle.

## Tests réalisés

| Texte | Résultat |
|---|---|
| J'adore ce restaurant. | Positive (score : 0.877) |
| Le service était horrible. | Negative (score : 0.996) |
| Je suis mitigé. | Neutral (score : 0.531) |

## Analyse

### Points forts

- Support multilingue.
- Compatible avec les avis en français et dans d'autres langues.
- Licence Apache-2.0 adaptée à un usage commercial.
- Classes directement compatibles avec l'objectif du projet.
- Intégration simple avec Hugging Face Transformers.

### Limites

- Moins spécialisé pour le français qu'un modèle uniquement francophone.
- Certaines phrases très courtes ou ambiguës peuvent être difficiles à classifier.

## Décision

Ce modèle a été retenu pour l'API FastAPI grâce à son compromis entre flexibilité, licence et capacité multilingue.

---

# Comparaison finale

## ac0hik/Sentiment_Analysis_French

- Français uniquement.
- Très performant pour les textes francophones.
- Licence MIT.
- Pas adapté à une évolution multilingue.

## clapAI/roberta-base-multilingual-sentiment

- Modèle multilingue.
- Supporte le français.
- Licence Apache-2.0.
- Compatible avec une plateforme e-commerce pouvant recevoir plusieurs langues.

---

# Choix final

Le modèle retenu est :

`clapAI/roberta-base-multilingual-sentiment`

Ce choix est motivé par :

- sa licence compatible avec un usage commercial ;
- son support multilingue ;
- sa capacité à classifier trois sentiments ;
- son intégration simple dans une API FastAPI.

Le modèle est chargé une seule fois au démarrage de l'application afin d'éviter un rechargement à chaque requête HTTP.


---

# Modèle utilisé pour la détection d'urgence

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