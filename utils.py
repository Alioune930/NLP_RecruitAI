# utils.py
import os
import json

EXEMPLES_OFFRES = [
    {
        "titre": "Stage en cybersécurité à Rabat",
        "type": "stage",
        "durée": "2 mois",
        "domaine": "cybersécurité",
        "lieu": "Rabat",
        "période": "été"
    },
    {
        "titre": "Alternance en marketing digital à Casablanca",
        "type": "alternance",
        "durée": "6 mois",
        "domaine": "marketing",
        "lieu": "Casablanca",
        "période": "septembre"
    },
    {
        "titre": "Emploi développeur backend à Fès",
        "type": "emploi",
        "domaine": "développement",
        "lieu": "Fès",
        "période": "été"
    },
    {
        "titre": "Freelance Data Science à distance",
        "type": "freelance",
        "domaine": "data science",
        "lieu": "Remote"
    }
]

def verifier_ou_regenerer_offres(path="data/offres.json"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    # Si le fichier est vide ou inexistant
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        print(f"[INFO] Génération de données d'exemple dans {path}")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(EXEMPLES_OFFRES, f, ensure_ascii=False, indent=2)
