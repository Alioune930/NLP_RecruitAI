# NLP_RecruitAI – Module de compréhension des requêtes utilisateur

Ce projet a pour objectif de concevoir un module de **traitement du langage naturel (NLP)** permettant d’extraire des critères pertinents à partir de phrases formulées naturellement par les utilisateurs, dans le cadre d’un système de recherche d’offres d’emploi ou de stage.

---

## Objectif du projet

L'utilisateur saisit une phrase libre comme :  
> "Je cherche une alternance en marketing à Casablanca cet été"

Le module extrait automatiquement les **critères suivants** :
- `type` (stage, alternance, emploi, freelance)
- `durée` (2 mois, 6 semaines…)
- `domaine` (cybersécurité, droit, communication, etc.)
- `lieu` (ville reconnue)
- `période` (été, juin, 2025…)

Il est également possible de faire du **matching avec des offres simulées**, stockées dans un fichier `offres.json`, ou d’envoyer uniquement les critères au backend.

---

## Organisation du projet

```
NLP_RecruitAI/
├── analyseur.py        # Code NLP pour extraire les critères depuis une phrase
├── bd.py               # Lecture du fichier offres.json simulé
├── matching.py         # Fonction de comparaison entre critères et offres
├── main.py             # Lance une extraction + matching complet
├── tests_nlp.py        # Simule des phrases naturelles et affiche les extractions
├── utils.py            # Génère un fichier offres.json d'exemple si absent
├── data/
│   └── offres.json     # Offres simulées pour les tests et le matching
├── requirements.txt    # Librairies nécessaires
└── README.md           # Documentation (ce fichier)
```

---

## Installation

1. Crée un environnement virtuel et active-le :
```bash
python -m venv .venv
.venv\Scripts\activate         # Windows
source .venv/bin/activate        # macOS/Linux
```

2. Installe les dépendances :
```bash
pip install -r requirements.txt
python -m spacy download fr_core_news_md
```

---

## Exécuter le module principal (`main.py`)

```bash
python main.py
```

Ce script :
- demande une phrase utilisateur (exemple prédéfini ou input)
- extrait les critères avec `analyseur.py`
- charge les offres avec `bd.py`
- effectue un filtrage avec `matching.py`
- affiche les résultats

> Si `offres.json` est vide ou manquant, `utils.py` en génère un automatiquement.

---

## Tester l’analyseur (`tests_nlp.py`)

```bash
python tests_nlp.py
```

Ce fichier teste différentes **phrases naturelles** pour vérifier que l’analyse NLP fonctionne bien, même avec :
- des phrases incomplètes
- des formulations variées
- des synonymes et langues mixtes (anglais/français)

Il affiche pour chaque phrase les critères extraits.

---

## À propos du fichier `offres.json`

Ce fichier contient des offres d’emploi/stage au format suivant :

```json
{
  "titre": "Stage en cybersécurité à Rabat",
  "type": "stage",
  "durée": "2 mois",
  "domaine": "cybersécurité",
  "lieu": "Rabat",
  "période": "été"
}
```

Tu peux en ajouter manuellement ou laisser `utils.py` le générer automatiquement.

---

## Ce que fait le module
- Comprend des phrases utilisateur sans formulaire structuré
- Extrait les critères principaux (même partiels)
- Permet un matching simple avec des offres simulées

---

## Améliorations futures possibles

- Ajout d’une API REST (FastAPI) pour intégrer avec un frontend web
- Connexion à une vraie base de données de l’application
- Meilleure gestion des fautes, synonymes, variations
- Détection automatique des compétences/technos

---

## Auteur

Projet réalisé dans le cadre d’un stage en NLP pour Recruit.AI (2025)